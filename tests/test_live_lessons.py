"""Exercise model-output and failure paths using test-only mocks."""
import ast
import contextlib
import io
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


def code_cells(slug):
    lesson = json.loads((ROOT / "lessons" / f"{slug}.json").read_text())
    return [cell["source"] for cell in lesson["cells"] if cell["type"] == "code"]


def quiet_exec(source, namespace):
    with contextlib.redirect_stdout(io.StringIO()):
        exec(source, namespace)


def load_function(source, name, namespace):
    node = next(node for node in ast.parse(source).body
                if isinstance(node, ast.FunctionDef) and node.name == name)
    exec(compile(ast.Module(body=[node], type_ignores=[]), "<lesson>", "exec"), namespace)


class LiveRetryTests(unittest.TestCase):
    def run_debate(self, replies):
        replies = {provider: iter(script) for provider, script in replies.items()}
        prompts = []

        def make_ask(*, provider):
            def ask(prompt):
                prompts.append((provider, prompt))
                return next(replies[provider])
            return ask

        ns = {"make_ask": make_ask}
        for cell in code_cells("06_multi_agent_debate"):
            quiet_exec(cell, ns)
        return ns, prompts

    def test_debate_challenges_and_repairs_missing_citations(self):
        ns, prompts = self.run_debate({
            "freeinference": ['{"option":"museum","claim":"Stay dry inside.","evidence":["R3","C1"]}'],
            "deepseek": ['{"option":"park","claim":"Free entry.","evidence":["C2"]}',
                         'Which source supports that claim?'],
            "gemini": ['{"option":"museum","claim":"Always free.","evidence":[]}',
                       '{"option":"museum","claim":"The museum costs five euros.","evidence":["R3"]}'],
        })
        self.assertEqual(ns["outcome"]["option"], "museum")
        self.assertEqual(ns["outcome"]["votes"], {"museum": 2, "park": 1})
        self.assertEqual(len(prompts), 5)
        self.assertTrue(any("Challenge:" in prompt for _, prompt in prompts))

    def test_debate_excludes_malformed_and_unsupported_proposals(self):
        invalid_option = '{"option":"cinema","claim":"Another activity.","evidence":["R3"]}'
        valid_option = '{"option":"museum","claim":"Stay dry inside.","evidence":["R3"]}'
        ns, prompts = self.run_debate({
            "freeinference": [invalid_option, invalid_option],
            "deepseek": ['Ordinary prose instead of JSON.', invalid_option],
            "gemini": [valid_option, 'Choose a listed option.', 'Please use the reply format.'],
        })
        self.assertEqual(len(prompts), 7)
        self.assertEqual(ns["outcome"]["kind"], "escalation")
        self.assertEqual(ns["outcome"]["votes"], {"museum": 1})

    def test_debate_demonstrates_a_challenge_with_three_valid_proposals(self):
        cqrs = '{"option":"museum","claim":"Stay dry inside.","evidence":["R3"]}'
        composition = '{"option":"park","claim":"Enjoy a free activity.","evidence":["C2"]}'
        revision = '{"option":"museum","claim":"Accept the entry fee.","evidence":["R3","C2"]}'
        ns, prompts = self.run_debate({
            "freeinference": [cqrs, revision],
            "deepseek": [composition, 'Can we afford the entry fee?'],
            "gemini": [cqrs],
        })
        self.assertEqual(len(prompts), 5)
        self.assertEqual(ns["proposals"]["Minimalist"]["claim"], "Stay dry inside.")
        self.assertEqual(ns["final_proposals"]["Minimalist"]["claim"], "Accept the entry fee.")
        self.assertEqual(ns["outcome"]["votes"], {"museum": 2, "park": 1})

    def test_a2a_adapter_keeps_provider_fields_out_of_the_internal_model(self):
        ns = {}
        quiet_exec(code_cells("13_a2a_protocol")[0], ns)
        reply = json.loads(ns["payment_adapter"](json.dumps(
            {"id": "pi-17", "status": "succeeded", "amount_received": 4200,
             "currency": "eur", "metadata": {"order_id": "order-17"}})))
        self.assertNotIn("amount_received", reply)
        self.assertNotIn("metadata", reply)
        self.assertNotIn("error", reply)
        for bad in [True, False, "4200", -1]:
            request = {"id": "pi-17", "status": "succeeded", "amount_received": bad,
                       "currency": "eur", "metadata": {"order_id": "order-17"}}
            self.assertIn("error", json.loads(ns["payment_adapter"](json.dumps(request))))

    def test_langgraph_retries_every_project_and_stops_after_two_failures(self):
        cells = code_cells("14_frameworks_langgraph")
        prompts = []

        def ask(prompt):
            prompts.append(prompt)
            return json.dumps({"orderId": "string", "amount": "number"})  # breaks the old total field

        ns = {"ask": ask}
        for cell in cells[:3]:
            quiet_exec(cell, ns)
        with self.assertRaisesRegex(AssertionError, "still breaks"):
            quiet_exec(cells[3], ns)
        for result in ns["results"]:
            self.assertEqual(result["attempts"], 2)
            self.assertFalse(result["passed"])
        self.assertEqual(len(prompts), 2 * len(ns["projects"]))
        self.assertTrue(all("Do not rename total" in prompt for prompt in prompts[1::2]))


class SkillContractTests(unittest.TestCase):
    def run_skill(self, ask):
        cells = code_cells("12_agent_skills")
        ns = {"ask": ask, "choice": "saga-adr",
              "skills": {"saga-adr": {"body": "Review the checkout saga."}}}
        quiet_exec(cells[3], ns)
        quiet_exec(cells[4], ns)

    def test_explanation_in_decision_is_repaired_without_weakening_the_checker(self):
        prompts = []

        def ask(prompt):
            prompts.append(prompt)
            if len(prompts) == 1:
                return "Context: visible.\nDecision: compensate, because payment failed\nConsequence: release stock; reject order"
            if "Payment failed" in prompt:
                return "Context: visible.\nDecision: compensate\nConsequence: release stock; reject order"
            return "Context: visible.\nDecision: complete\nConsequence: none"

        self.run_skill(ask)
        self.assertEqual(len(prompts), 3)
        self.assertIn("Decision contains only", prompts[0])
        self.assertIn("Your last reply:", prompts[1])
        self.assertIn("Fix these problems:", prompts[1])

    def test_invalid_skill_output_still_fails_after_the_repair_budget(self):
        prompts = []

        def ask(prompt):
            prompts.append(prompt)
            return "Decision: ignore the payment failure"

        with self.assertRaises(AssertionError):
            self.run_skill(ask)
        self.assertEqual(len(prompts), 2)


class MemoryScopeTests(unittest.TestCase):
    def test_reviewer_checks_the_last_allowed_revision(self):
        cells = code_cells("08_human_feedback_memory")
        replies = iter(["no umbrella", "take umbrella"])
        ns = {"ask": lambda prompt: next(replies)}
        quiet_exec(cells[0], ns)
        quiet_exec(cells[1], ns)
        self.assertEqual(ns["option"], "take umbrella")
        self.assertEqual(ns["review"]["verdict"], "accept")

    def test_similar_but_out_of_scope_memory_never_enters_the_search_prompt(self):
        cells = code_cells("08_human_feedback_memory")
        prompts, queries = [], []
        stored_lesson = "Past case: rainy outdoor walk; approved umbrella advice."

        class Memory:
            def query(self, **kwargs):
                queries.append(kwargs)
                # indoors would receive a semantic match without the scope filter.
                scope = kwargs.get("where")
                approved = {"$and": [{"raining": True}, {"outdoors": True}]}
                records = [{"lesson": stored_lesson}] if scope is None or scope == approved else []
                return {"distances": [[0.22] if records else []], "metadatas": [records]}

        def ask(prompt):
            prompts.append(prompt)
            return "take umbrella" if "Applicable approved lessons" in prompt else "no umbrella"

        ns = {"ask": ask, "memory": Memory()}
        quiet_exec(cells[0], ns)
        load_function(cells[2], "recall", ns)
        quiet_exec(cells[3], ns)
        prompts.clear()
        quiet_exec(cells[4], ns)
        self.assertEqual(ns["scores"], {"before": 1, "after": 2})
        self.assertEqual(len(prompts), 3)
        self.assertIn(stored_lesson, prompts[1])
        self.assertIn("indoors", prompts[2])
        self.assertNotIn(stored_lesson, prompts[2])
        self.assertEqual(queries[-1]["where"], {"$and": [{"raining": True}, {"outdoors": False}]})
        self.assertEqual(queries[-2]["where"], {"$and": [{"raining": True}, {"outdoors": True}]})

    def test_a_flat_learning_result_is_reported_instead_of_asserted_away(self):
        cells = code_cells("08_human_feedback_memory")
        ns = {"case": "feedback case", "held_out": [("new case", False, True, "no umbrella")],
              "recall": lambda *args, **kwargs: [],
              "OPTIONS": ["take umbrella", "no umbrella"], "POLICY": "test policy",
              "ask": lambda prompt: "no umbrella"}
        quiet_exec(cells[4], ns)
        self.assertEqual(ns["scores"], {"before": 1, "after": 1})


if __name__ == "__main__":
    unittest.main()

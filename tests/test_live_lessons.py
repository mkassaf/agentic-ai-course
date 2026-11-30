"""Exercise model-output and failure paths using test-only mocks."""
import contextlib
import io
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


def code_cells(slug, *, core_only=False):
    lesson = json.loads((ROOT / "lessons" / f"{slug}.json").read_text())
    return [cell["source"] for cell in lesson["cells"]
            if cell["type"] == "code" and (not core_only or not cell.get("optional"))]


def quiet_exec(source, namespace):
    with contextlib.redirect_stdout(io.StringIO()):
        exec(source, namespace)


class LiveRetryTests(unittest.TestCase):
    def run_debate(self, replies, *, three_families=True):
        replies = {provider: iter(script) for provider, script in replies.items()}
        prompts, opened = [], []

        def make_ask(*, provider):
            opened.append(provider)

            def ask(prompt):
                prompts.append((provider, prompt))
                return next(replies[provider])
            return ask

        ns = {"make_ask": make_ask}
        cells = code_cells("06_multi_agent_debate", core_only=True)
        if three_families:
            cells[1] = cells[1].replace("use_three_families = False", "use_three_families = True")
        for cell in cells:
            quiet_exec(cell, ns)
        self.assertEqual(opened, ["freeinference", "deepseek", "gemini"] if three_families else ["deepseek"])
        return ns, prompts

    def test_debate_challenges_and_repairs_missing_citations(self):
        ns, prompts = self.run_debate({
            "freeinference": ['{"option":"museum","claim":"Stay dry inside.","evidence":["R3","C1"]}',
                              'Which source supports that claim?'],
            "deepseek": ['{"option":"park","claim":"Free entry.","evidence":["R2"]}'],
            "gemini": ['{"option":"museum","claim":"Always free.","evidence":[]}',
                       '{"option":"museum","claim":"The museum fits our budget.","evidence":["R3","C2"]}'],
        })
        self.assertEqual(ns["initial"]["votes"], {"museum": 1, "park": 1})
        self.assertEqual(ns["outcome"]["option"], "museum")
        self.assertEqual(ns["outcome"]["votes"], {"museum": 2, "park": 1})
        self.assertEqual(set(ns["outcome"]["dissent"]), {"Comfort reviewer"})
        self.assertEqual(len(prompts), 5)
        self.assertIn("Challenge:", prompts[-1][1])
        self.assertNotEqual(ns["transcript"][0]["critic"], ns["transcript"][0]["target"])

    def test_debate_excludes_malformed_and_unsupported_proposals(self):
        invalid = '{"option":"cinema","claim":"Another activity.","evidence":["R3"]}'
        valid = '{"option":"museum","claim":"Stay dry inside.","evidence":["R3"]}'
        ns, prompts = self.run_debate({
            "freeinference": [invalid, invalid, "Choose a listed place."],
            "deepseek": ["Ordinary prose.", "Which fact supports that choice?", invalid],
            "gemini": [valid],
        })
        self.assertEqual(len(prompts), 7)
        self.assertEqual(ns["outcome"]["kind"], "escalation")
        self.assertEqual(ns["outcome"]["votes"], {"museum": 1})
        proposals = {**ns["updated"], "Unregistered reviewer": json.loads(valid)}
        self.assertEqual(ns["tally"](proposals, ns["options"], ns["sources"]), ns["outcome"])

    def test_debate_challenges_a_dissenting_proposal_on_one_model_by_default(self):
        museum = '{"option":"museum","claim":"Stay dry inside.","evidence":["R3"]}'
        park = '{"option":"park","claim":"Enjoy a free activity.","evidence":["R2"]}'
        revision = '{"option":"museum","claim":"Accept the entry fee.","evidence":["R3","C2"]}'
        ns, prompts = self.run_debate({
            "deepseek": [museum, park, museum, "Can we afford the entry fee?", revision],
        }, three_families=False)
        self.assertEqual(len(prompts), 5)
        self.assertTrue(all("Earlier proposal:" not in prompt for _, prompt in prompts[:3]))
        self.assertEqual(ns["targets"], ["Comfort reviewer"])
        self.assertEqual(ns["proposals"]["Comfort reviewer"]["claim"], "Enjoy a free activity.")
        self.assertEqual(ns["updated"]["Comfort reviewer"]["claim"], "Accept the entry fee.")
        self.assertEqual(ns["outcome"]["votes"], {"museum": 3})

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
        cells = code_cells("08_human_feedback_memory", core_only=True)
        replies = iter(["sink", "sink", "rinse station"])
        ns = {"ask": lambda prompt: next(replies)}
        for cell in cells[:4]:
            quiet_exec(cell, ns)
        self.assertEqual(ns["revised"], "rinse station")
        self.assertEqual(ns["review"](ns["revised"]), "accepted")
        self.assertEqual(ns["working_notes"], [])
        self.assertEqual(len(ns["archive"]), 1)

    def test_failed_revision_cannot_be_archived(self):
        cells = code_cells("08_human_feedback_memory", core_only=True)
        ns = {"ask": lambda prompt: "sink"}
        for cell in cells[:2]:
            quiet_exec(cell, ns)
        with self.assertRaisesRegex(ValueError, "No approved revision"):
            quiet_exec(cells[2], ns)
        quiet_exec(cells[3], ns)
        self.assertEqual(ns["archive"], [])

    def test_archive_cannot_save_an_edit_made_after_approval(self):
        cells = code_cells("08_human_feedback_memory", core_only=True)
        replies = iter(["sink", "rinse station"])
        ns = {"ask": lambda prompt: next(replies)}
        for cell in cells[:3]:
            quiet_exec(cell, ns)
        approved = ns["feedback"]
        group_context = ns["approved_scope"].copy()
        ns["feedback"] = "Use the rinse station for everyone."
        ns["approved_scope"]["group_session"] = False
        quiet_exec(cells[3], ns)
        self.assertEqual(ns["recall"](ns["archive"], group_context), [approved])
        self.assertEqual(ns["recall"](ns["archive"], ns["approved_scope"]), [])

    def test_out_of_scope_memory_never_enters_a_prompt(self):
        cells = code_cells("08_human_feedback_memory", core_only=True)
        prompts = []

        def ask(prompt):
            prompts.append(prompt)
            return "rinse station" if "keep the sink clear" in prompt else "sink"

        ns = {"ask": ask}
        for cell in cells[:5]:
            quiet_exec(cell, ns)
        prompts.clear()
        for cell in cells[5:]:
            quiet_exec(cell, ns)
        self.assertEqual(ns["scores"], {"before": 1, "after": 2})
        self.assertEqual(len(prompts), 3)
        self.assertIn(ns["feedback"], prompts[1])
        self.assertIn("by myself", prompts[2])
        self.assertNotIn(ns["feedback"], prompts[2])

    def test_a_flat_learning_result_is_reported_instead_of_asserted_away(self):
        cells = code_cells("08_human_feedback_memory", core_only=True)
        ns = {"results": [("sink", "sink", "sink")], "archive": [], "recall": lambda *_: []}
        quiet_exec(cells[6], ns)
        self.assertEqual(ns["scores"], {"before": 1, "after": 1})


if __name__ == "__main__":
    unittest.main()

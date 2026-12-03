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
    def run_outing_cell(self, index, replies):
        prompts = []
        script = iter(replies)

        def ask(prompt):
            prompts.append(prompt)
            return next(script)

        outing = "It is raining. The park is free, the museum costs €20, and a €25 budget includes a €7 lunch."
        namespace = {"ask": ask, "outing": outing}
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            exec(code_cells("06_multi_agent_debate", core_only=True)[index], namespace)
        self.assertEqual(len(prompts), len(replies))
        self.assertIn(outing, prompts[0])
        return prompts, output.getvalue()

    def test_three_agents_hand_their_notes_down_the_chain(self):
        budget = "The park leaves €25 for lunch and the museum leaves €5."
        comfort = "Only the museum keeps you dry, but €5 is a thin lunch."
        plan = "Choose the museum only if lunch costs €5 or less; otherwise the park."
        prompts, output = self.run_outing_cell(0, [budget, comfort, plan])
        self.assertIn(budget, prompts[1])
        self.assertIn(budget, prompts[2])
        self.assertIn(comfort, prompts[2])
        positions = [output.index(line) for line in (budget, comfort, plan)]
        self.assertEqual(positions, sorted(positions))

    def test_voting_keeps_ballots_independent_and_counts_a_majority(self):
        prompts, museum_result = self.run_outing_cell(1, ["  MUSEUM  ", "museum", "park"])
        second_prompts, park_result = self.run_outing_cell(1, ["park", "park", "museum"])
        self.assertEqual(prompts, second_prompts)
        self.assertEqual(len(set(prompts)), 3)
        self.assertIn("museum", museum_result.strip().splitlines()[-1].lower())
        self.assertIn("park", park_result.strip().splitlines()[-1].lower())

    def test_voting_needs_two_matching_valid_ballots(self):
        for replies in [["museum", "park", "cinema"], ["museum", "cinema", "cinema"]]:
            with self.subTest(replies=replies):
                _, output = self.run_outing_cell(1, replies)
                self.assertIn("no majority", output.strip().splitlines()[-1].lower())

    def test_roles_build_one_message_from_specialised_parts(self):
        facts = "• Park: 0 euros.\n• Museum: 20 euros."
        draft = "Let's visit the museum; bring €5 for lunch."
        message = "Let's visit the museum. Lunch must cost €5 or less."
        prompts, output = self.run_outing_cell(2, [facts, draft, message])
        self.assertIn(facts, prompts[1])
        self.assertIn(facts, prompts[2])
        self.assertIn(draft, prompts[2])
        positions = [output.index(line) for line in (facts, draft, message)]
        self.assertEqual(positions, sorted(positions))

    def test_debate_loops_until_the_critic_agrees(self):
        proposal = "Visit the museum for a dry afternoon."
        challenge = "Does a €7 lunch fit after the entry fee?"
        revision = "The €27 total exceeds the budget. Choose the park."
        prompts, output = self.run_outing_cell(3, [proposal, challenge, revision, "OK"])
        self.assertIn(proposal, prompts[1])
        self.assertIn(proposal, prompts[2])
        self.assertIn(challenge, prompts[2])
        self.assertIn(revision, prompts[3])
        self.assertNotIn(challenge, prompts[3])
        positions = [output.index(line) for line in (proposal, challenge, revision)]
        self.assertEqual(positions, sorted(positions))
        self.assertIn("the loop stops", output.lower())
        self.assertIn(f"Final recommendation: {revision}", output)

    def test_debate_can_stop_after_the_first_round(self):
        proposal = "Visit the park with raincoats."
        prompts, output = self.run_outing_cell(3, [proposal, "OK"])
        self.assertEqual(len(prompts), 2)
        self.assertIn("Round 1: the critic replies OK", output)
        self.assertIn(f"Final recommendation: {proposal}", output)

    def test_debate_stops_at_the_round_limit(self):
        replies = ["p1", "q1", "p2", "q2", "p3", "q3", "p4"]
        _, output = self.run_outing_cell(3, replies)
        self.assertIn("the group decides", output.lower())
        self.assertNotIn("the loop stops", output.lower())
        self.assertIn("Final recommendation: p4", output)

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

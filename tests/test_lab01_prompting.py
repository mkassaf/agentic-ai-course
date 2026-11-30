"""Check how Lab 01 changes the messages, carries context, and validates replies."""
import contextlib
import io
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
LESSON = json.loads((ROOT / 'lessons/01_prompting_evaluation.json').read_text())
CELLS = [cell['source'] for cell in LESSON['cells'] if cell['type'] == 'code' and not cell.get('optional')]


class ScriptedClient:
    def __init__(self, responses):
        self.responses = iter(responses)
        self.calls = []
        self.trace = []

    def ask(self, prompt, **kwargs):
        self.calls.append((prompt, kwargs))
        self.trace.append({'output_tokens': 20, 'latency_s': 0.5})
        return next(self.responses)


def run(cell, namespace):
    with contextlib.redirect_stdout(io.StringIO()) as output:
        exec(CELLS[cell], namespace)
    return output.getvalue()


class PromptingLessonTests(unittest.TestCase):
    def test_each_comparison_changes_one_message_role(self):
        client = ScriptedClient(['eight', '8', '6'])
        namespace = {'plain': client}
        run(0, namespace)
        run(1, namespace)
        words, digits, ant = client.calls
        self.assertEqual(words[0], digits[0])
        self.assertNotEqual(words[1]['system'], digits[1]['system'])
        self.assertEqual(digits[1]['system'], ant[1]['system'])
        self.assertNotEqual(digits[0], ant[0])

    def test_follow_up_carries_the_actual_previous_response(self):
        client = ScriptedClient(['actual model recommendation', 'please supply context', 'trade-off'])
        run(2, {'plain': client})
        chosen, without, with_context = client.calls
        self.assertIn('actual model recommendation', with_context[0])
        self.assertNotIn('actual model recommendation', chosen[0])
        self.assertNotIn('actual model recommendation', without[0])
        self.assertTrue(with_context[0].endswith(without[0]))
        self.assertEqual(without[1], with_context[1])

    def test_validation_rejects_wrong_decision_and_malformed_json(self):
        for reply, expected in [
            ('{"decision":"umbrella","reason":"Heavy rain."}', 'Valid format: True | Expected decision: True'),
            ('{"decision":"sunglasses","reason":"Sunshine."}', 'Valid format: True | Expected decision: False'),
            ('not JSON', 'Valid format: False'),
            ('[]', 'Valid format: False'),
            ('{"decision":"umbrella","reason":"  "}', 'Valid format: False'),
        ]:
            with self.subTest(reply=reply):
                client = ScriptedClient([reply] * 2)
                namespace = {'plain': client}
                run(3, namespace)
                output = run(4, namespace)
                self.assertEqual(output.count(expected), 2)
                self.assertEqual(len(client.calls), 2)

    def test_thinking_comparison_shares_one_puzzle_and_has_an_independent_answer(self):
        plain = ScriptedClient(['Friday'])
        thinking = ScriptedClient(['Wednesday'])
        output = run(5, {'plain': plain, 'thinking': thinking})
        self.assertEqual(plain.calls, thinking.calls)
        self.assertEqual(len(plain.calls), 1)
        self.assertIn('Thinking Off: Friday | matches Python: False', output)
        self.assertIn('Thinking On: Wednesday | matches Python: True', output)
        self.assertIn('Output tokens: 20', output)


if __name__ == '__main__':
    unittest.main()

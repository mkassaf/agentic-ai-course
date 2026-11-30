"""Check the handoffs and quality gates in the Lab 03 recipe chain."""
import contextlib
import io
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
LESSON = json.loads((ROOT / 'lessons/03_prompt_chaining.json').read_text())
STEPS = [cell['source'] for cell in LESSON['cells'] if cell['type'] == 'code' and not cell.get('optional')]


class PromptChainTests(unittest.TestCase):
    def test_each_answer_reaches_the_next_call(self):
        replies = iter([
            'Vegetable pasta', '["pasta", "tomatoes", "spinach"]',
            '["Boil pasta.", "Cook tomatoes.", "Add spinach and toss."]',
        ])
        prompts = []

        def ask(prompt):
            prompts.append(prompt)
            return next(replies)

        namespace = {'ask': ask}
        with contextlib.redirect_stdout(io.StringIO()):
            for step in STEPS:
                exec(step, namespace)

        self.assertEqual(len(prompts), 3)
        self.assertIn('Vegetable pasta', prompts[1])
        self.assertIn('Vegetable pasta', prompts[2])
        self.assertIn(json.dumps(namespace['ingredients']), prompts[2])
        self.assertEqual(len(namespace['recipe']), 3)

    def test_bad_ingredients_clear_previous_handoff_and_stop_chain(self):
        replies = iter([
            'Vegetable pasta', '["pasta", "tomatoes", "spinach"]',
            '["Boil pasta.", "Cook tomatoes.", "Add spinach and toss."]',
            '[123, null, {}]',
        ])
        prompts = []

        def ask(prompt):
            prompts.append(prompt)
            return next(replies)

        namespace = {'ask': ask}
        with contextlib.redirect_stdout(io.StringIO()):
            for step in STEPS:
                exec(step, namespace)
            with self.assertRaisesRegex(ValueError, 'Quality gate'):
                exec(STEPS[2], namespace)
            self.assertIsNone(namespace['ingredients'])
            self.assertIsNone(namespace['recipe'])
            with self.assertRaisesRegex(ValueError, 'Complete Step 3'):
                exec(STEPS[3], namespace)
        self.assertEqual(len(prompts), 4)

    def test_gate_explains_malformed_or_repeated_entries(self):
        namespace = {'ask': lambda prompt: 'Rice bowl'}
        with contextlib.redirect_stdout(io.StringIO()) as output:
            exec(STEPS[1], namespace)
        self.assertIn('Quality gate: expected 3 distinct entries.', output.getvalue())
        for reply, message in (
            ('```json\n["rice","beans","corn"]\n```', 'expected JSON without extra text'),
            ('["rice","beans"," "]', 'expected 3 nonempty strings'),
            ('["rice","beans"]', 'expected 3 nonempty strings'),
            ('["Rice","beans"," rice "]', 'expected 3 distinct entries'),
        ):
            with self.subTest(reply=reply), self.assertRaisesRegex(ValueError, message):
                namespace['checked_list'](reply, 3)


if __name__ == '__main__':
    unittest.main()

"""Check the controlled prompting comparisons without making model requests."""
import contextlib
import importlib.util
import io
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def run_prompting_step():
    lesson = json.loads((ROOT / 'lessons/00_rules_and_llms.json').read_text())
    examples, comparison = (
        cell for cell in lesson['cells']
        if cell['type'] == 'code' and ('demonstrations = [' in cell['source'] or 'shot_prompts = {}' in cell['source'])
    )
    prompts = []
    replies = iter(['Delivery', 'Delivery', 'Billing'])

    def ask(prompt):
        prompts.append(prompt)
        return next(replies)

    options = {'preserved': True}
    namespace = {'ask': ask, 'prompt': 'original', 'options': options}
    with contextlib.redirect_stdout(io.StringIO()):
        exec(examples['source'], namespace)
        exec(comparison['source'], namespace)
    return comparison, prompts, namespace, options


class PromptingTechniqueTests(unittest.TestCase):
    def test_shot_comparison_changes_examples_and_keeps_the_task_constant(self):
        cell, prompts, namespace, _ = run_prompting_step()
        self.assertFalse(cell.get('optional', False))
        self.assertEqual(len(prompts), 3)
        demonstrations = namespace['demonstrations']
        self.assertEqual(len(demonstrations), 5)
        self.assertEqual(len(set(demonstrations)), 5)
        message = namespace['customer_message']
        instruction = namespace['label_request']
        self.assertIn('package', message)
        self.assertIn('Billing, Delivery, or Login', instruction)
        self.assertEqual(namespace['shot_answers'], {0: 'Delivery', 1: 'Delivery', 5: 'Billing'})
        self.assertTrue(demonstrations[0].endswith('Category: Delivery'))

        for call, expected_examples in zip(prompts, (0, 1, 5)):
            with self.subTest(examples=expected_examples):
                self.assertEqual(call.count(message), 1)
                self.assertEqual(call.count(instruction), 1)
                for index, example in enumerate(demonstrations):
                    if index < expected_examples:
                        self.assertEqual(call.count(example), 1)
                        self.assertLess(call.index(example), call.index(message))
                    else:
                        self.assertNotIn(example, call)

    def test_one_example_uses_two_requests_and_invalid_labels_prevent_a_comparison(self):
        comparison, _, namespace, _ = run_prompting_step()
        namespace['demonstrations'] = namespace['demonstrations'][:1]
        replies = iter(['Delivery', 'Billing.'])
        namespace['ask'] = lambda prompt: next(replies)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            exec(comparison['source'], namespace)
        self.assertEqual(namespace['shot_answers'], {0: 'Delivery', 1: 'Billing.'})
        self.assertNotIn('Category changed:', output.getvalue())
        self.assertIn('allowed labels', output.getvalue())

    def test_comparison_preserves_the_original_prompt_and_provider_options(self):
        _, _, namespace, options = run_prompting_step()
        self.assertEqual(namespace['prompt'], 'original')
        self.assertIs(namespace['options'], options)
        self.assertEqual(options, {'preserved': True})

    def test_generated_diagram_is_current_and_linked_from_lab_notebook_and_site(self):
        spec = importlib.util.spec_from_file_location(
            'prompting_diagram', ROOT / 'scripts/build_prompting_diagram.py')
        diagram = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(diagram)
        self.assertEqual(diagram.OUTPUT.read_text(), diagram.render())
        _, _, namespace, _ = run_prompting_step()
        self.assertEqual(diagram.ROUTING_QUESTION, namespace['customer_message'])
        self.assertEqual(diagram.ROUTING_INSTRUCTION, namespace['label_request'])
        self.assertEqual([f'Message: {message}\nCategory: {category}' for message, category in diagram.DEMOS],
                         namespace['demonstrations'])

        image_path = 'assets/images/prompt-techniques.svg'
        lesson = json.loads((ROOT / 'lessons/00_rules_and_llms.json').read_text())
        self.assertIn(image_path, '\n'.join(cell['source'] for cell in lesson['cells']))
        notebook = json.loads((ROOT / 'notebooks/00_rules_and_llms.ipynb').read_text())
        self.assertIn(image_path, '\n'.join(''.join(cell['source']) for cell in notebook['cells']))

        javascript = (ROOT / 'assets/course.js').read_text()
        labs = re.search(r'const labs = (\[.*?\n\]);', javascript, re.S)
        self.assertIsNotNone(labs)
        lab = next(lab for lab in json.loads(labs[1]) if lab['id'] == '00')
        self.assertEqual(lab['picture']['src'], image_path)
        self.assertTrue(lab['picture']['alt'])


if __name__ == '__main__':
    unittest.main()

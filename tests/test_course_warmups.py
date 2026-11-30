"""Exercise the introductory examples without sending any model requests."""
import contextlib
import io
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class WarmupTests(unittest.TestCase):
    def test_examples_run_and_pass_the_context_forward(self):
        # MCP and A2A warm-ups run with the real SDKs in execute_notebooks.py.
        for number in ['09', '10', '12', '14', '15', '16', '17']:
            with self.subTest(lab=number):
                path = next((ROOT / 'lessons').glob(number + '_*.json'))
                warmup = json.loads(path.read_text())['warmup']
                prompts = []

                def ask(prompt, **kwargs):
                    prompts.append((prompt, kwargs))
                    return 'A sample answer.'

                class Client:
                    def ask(self, prompt, **kwargs):
                        return ask(prompt, **kwargs)

                namespace = {'ask': ask, 'plain': Client(), 'client': Client(),
                             'make_ask': lambda **kwargs: ask}
                with contextlib.redirect_stdout(io.StringIO()):
                    exec(warmup['code'], namespace)
                    for step in warmup.get('extra_steps', []):
                        exec(step['code'], namespace)
                if number == '12':
                    self.assertIn('Explain a term', prompts[0][0])
                if number == '14':
                    self.assertEqual(namespace['warm_graph'].compile().invoke({'message': 'Sam'})['message'],
                                     'Hello, Sam')

    def test_every_lab_starts_with_its_simple_example(self):
        for path in sorted((ROOT / 'notebooks').glob('*.ipynb')):
            with self.subTest(lab=path.stem):
                notebook = json.loads(path.read_text())
                cells = notebook['cells']
                code = [cell for cell in cells if cell['cell_type'] == 'code'
                        and 'setup' not in cell['metadata'].get('tags', [])]
                if int(path.name[:2]) <= 8:
                    heading = ''.join(cells[cells.index(code[0]) - 1]['source'])
                    self.assertTrue(heading.startswith('## Step 1 ·'))
                else:
                    self.assertIn('warmup', code[0]['metadata'].get('tags', []))
                warmup_index = cells.index(code[0])
                review_index = next(i for i, cell in enumerate(cells)
                                    if '\n## Think about the example' in '\n' + ''.join(cell['source'])
                                    or '\n### Think about the example' in ''.join(cell['source']))
                self.assertLess(warmup_index, review_index)


if __name__ == '__main__':
    unittest.main()

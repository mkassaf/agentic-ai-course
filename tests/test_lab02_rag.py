"""Check the full-library and retrieval comparison without model credentials."""
import contextlib
import io
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class RAGLessonTests(unittest.TestCase):
    def test_same_questions_compare_full_library_with_retrieved_notes(self):
        lesson = json.loads((ROOT / 'lessons/02_rag_systems.json').read_text())
        code = [cell['source'] for cell in lesson['cells'] if cell['type'] == 'code']
        prompts = []

        class Model:
            def __init__(self):
                self.trace = []

            def ask(self, prompt, *, system):
                prompts.append((prompt, system))
                self.trace.append({'input_tokens': len(prompt.split()) + 3})
                if 'weather' in prompt.splitlines()[0]:
                    return 'The library notes do not answer that question.'
                return '21 days [L1].' if 'How long' in prompt else 'The blue book drop [L2].'

        namespace = {'client': Model()}
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            for source in code[:3]:
                exec(source, namespace)
        notes = namespace['notes']
        self.assertEqual(len(notes), 6)
        self.assertEqual(len(prompts), 3)
        for prompt, _ in prompts:
            for note_id in notes:
                self.assertIn(f'[{note_id}]', prompt)

        class Search:
            def __init__(self):
                self.questions = []

            def query(self, *, query_texts, n_results):
                question = query_texts[0]
                self.questions.append(question)
                if n_results != 2:
                    raise AssertionError('Expected two retrieved notes')
                ids = ['L2', 'L3'] if 'return' in question else ['L1', 'L4']
                return {'ids': [ids], 'distances': [[0.1, 0.3]]}

        search = Search()
        namespace['collection'] = search
        with contextlib.redirect_stdout(output):
            for source in code[4:]:
                exec(source, namespace)

        self.assertEqual(search.questions, namespace['questions'])
        self.assertEqual(len(prompts), 6)
        for (baseline, baseline_system), (rag, rag_system) in zip(prompts[:3], prompts[3:]):
            self.assertEqual(baseline.splitlines()[0], rag.splitlines()[0])
            self.assertEqual(baseline_system, rag_system)
            self.assertLess(len(rag.split()), len(baseline.split()))
            self.assertEqual(sum(f'[{note_id}]' in rag for note_id in notes), 2)
        self.assertEqual(output.getvalue().count('Citation IDs valid: True'), 2)
        self.assertIn('Insufficient evidence: True', output.getvalue())
        self.assertIn('Citation IDs valid: not needed', output.getvalue())
        self.assertEqual(output.getvalue().count('Provider input tokens:'), 6)

        class ModelWithoutUsage(Model):
            def ask(self, prompt, *, system):
                answer = super().ask(prompt, system=system)
                self.trace[-1]['input_tokens'] = None
                return answer.replace('[L1]', '[L1] [S9]').replace('[L2]', '[L2] [L6')

        namespace['client'] = ModelWithoutUsage()
        missing_usage = io.StringIO()
        with contextlib.redirect_stdout(missing_usage):
            for source in [code[2], *code[5:]]:
                exec(source, namespace)
        self.assertIn('Provider input tokens: None → None', missing_usage.getvalue())
        self.assertEqual(missing_usage.getvalue().count('Citation IDs valid: False'), 2)


if __name__ == '__main__':
    unittest.main()

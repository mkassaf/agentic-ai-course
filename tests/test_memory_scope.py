"""Prevent approved studio advice from crossing its saved scope."""
import contextlib
import io
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class MemoryScopeTests(unittest.TestCase):
    def setUp(self):
        lesson = json.loads((ROOT / 'lessons/08_human_feedback_memory.json').read_text())
        sources = [cell['source'] for cell in lesson['cells']
                   if cell['type'] == 'code' and not cell.get('optional')]
        replies = iter(['sink', 'rinse station'])
        ns = {'ask': lambda prompt: next(replies)}
        with contextlib.redirect_stdout(io.StringIO()):
            for source in sources[:4]:
                exec(source, ns)
        self.store_lesson = ns['store_lesson']
        self.recall = ns['recall']
        self.archive = ns['archive']
        self.context = ns['approved_scope']

    def test_unknown_or_invalid_scope_returns_no_applicable_advice(self):
        for context in (
            {'group_session': None, 'washable_paint': True},
            {'group_session': True, 'washable_paint': None},
            {'group_session': True},
            {'group_session': 'true', 'washable_paint': True},
            {'group_session': True, 'washable_paint': 1},
        ):
            with self.subTest(context=context):
                self.assertEqual(self.recall(self.archive, context), [])

    def test_cannot_archive_a_lesson_with_empty_or_unknown_conditions(self):
        archive = []
        for context in ({}, {'group_session': None}):
            with self.subTest(context=context), self.assertRaisesRegex(ValueError, 'known approval conditions'):
                self.store_lesson(archive, 'Unscoped advice', context)
        self.assertEqual(archive, [])

    def test_both_approved_conditions_are_required(self):
        self.assertTrue(self.recall(self.archive, self.context))
        for key in self.context:
            with self.subTest(key=key):
                self.assertFalse(self.recall(self.archive, {**self.context, key: False}))

    def test_archive_preserves_its_saved_scope_if_original_changes(self):
        group = self.context.copy()
        self.context['group_session'] = False
        self.assertTrue(self.recall(self.archive, group))
        self.assertFalse(self.recall(self.archive, self.context))


if __name__ == '__main__':
    unittest.main()

"""Check the Lab 04 workshop tools and the Lab 05 trail agent."""
import contextlib
import io
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


def code_cells(slug):
    lesson = json.loads((ROOT / 'lessons' / f'{slug}.json').read_text())
    return [cell['source'] for cell in lesson['cells'] if cell['type'] == 'code' and not cell.get('optional')]


class Client:
    def __init__(self, replies):
        self.replies = iter(replies)
        self.calls = []

    def ask(self, prompt, *, system):
        self.calls.append((prompt, system))
        return next(self.replies)


def run_cells(cells, client=None):
    namespace = {'client': client}
    with contextlib.redirect_stdout(io.StringIO()):
        for cell in cells:
            exec(cell, namespace)
    return namespace


class ToolAgentTests(unittest.TestCase):
    cells = code_cells('04_why_tools')

    def test_lookup_validation_and_html_escaping(self):
        ns = run_cells(self.cells[:3])
        data = ns['lookup_record'](ns['workshops'], ' POTTERY ')
        self.assertEqual(data['name'], 'Pottery')
        self.assertEqual(ns['lookup_record'](ns['workshops'], 'missing'), {})
        self.assertEqual(ns['validate_record']({'name': 'Only'}), 'Invalid: missing owner')
        data['name'] = '<script>'
        self.assertIn('&lt;script&gt;', ns['format_html'](data))
        self.assertEqual(ns['workshops']['pottery']['name'], 'Pottery')

    def test_wrong_order_and_wrong_workshop_are_returned_to_the_model(self):
        client = Client([
            '{"tool":"format_html"}', '{"tool":"lookup_record","name":"Gardening"}',
            '{"tool":"lookup_record","name":"Pottery"}', '{"tool":"validate_record"}',
            '{"tool":"format_html"}',
        ])
        ns = run_cells(self.cells, client)
        self.assertEqual(ns['final_output'], ns['format_html'](ns['workshops']['pottery']))
        self.assertEqual({system for _, system in client.calls}, {ns['catalog_system']})
        self.assertIn('Request lookup_record next as JSON.', client.calls[1][0])
        self.assertIn('Look up the requested name: Pottery.', client.calls[2][0])
        self.assertIn('Make a clay bowl.', client.calls[3][0])
        self.assertIn('Valid', client.calls[4][0])

    def test_bad_json_retries_and_missing_record_stops(self):
        client = Client(['bad JSON', '{"tool":"lookup_record","name":"Dancing"}'])
        cells = [*self.cells[:-1], self.cells[-1].replace('target = "Pottery"', 'target = "Dancing"')]
        ns = run_cells(cells, client)
        self.assertEqual(ns['final_output'], 'Record not found: Dancing')
        self.assertIn('Request lookup_record next as JSON.', client.calls[1][0])
        self.assertEqual(len(client.calls), 2)

    def test_invalid_record_stops_before_formatting(self):
        incomplete = self.cells[0].replace('"owner": "Arts team"', '"owner": ""')
        client = Client(['{"tool":"lookup_record","name":"Pottery"}', '{"tool":"validate_record"}'])
        ns = run_cells([incomplete, *self.cells[1:]], client)
        self.assertEqual(ns['final_output'], 'Invalid: missing owner')
        self.assertEqual(len(client.calls), 2)


class ReActObservationTests(unittest.TestCase):
    cells = code_cells('05_react_agent')

    @staticmethod
    def step(action, value):
        return json.dumps({'reason': 'test', 'action': action, 'input': value})

    def test_premature_finish_becomes_an_observation_and_can_be_repaired(self):
        client = Client([
            self.step('finish', 'LILY'), self.step('look_up', 'trailhead'),
            self.step('look_up', 'pond'), self.step('finish', 'LILY'),
        ])
        ns = run_cells(self.cells, client)
        self.assertEqual(ns['answer'], 'LILY')
        self.assertIn('Read the required evidence', client.calls[1][0])
        self.assertIn('Visit the pond', client.calls[2][0])
        self.assertIn("Today's trail code is LILY.", client.calls[3][0])

    def test_wrong_stop_and_failed_lookup_do_not_unlock_finish(self):
        client = Client([
            'bad JSON', self.step('look_up', 'trailhead'), self.step('look_up', 'unknown'),
            self.step('look_up', 'lookout'), self.step('finish', 'SKY'),
        ])
        ns = run_cells(self.cells[:-1], client)
        with contextlib.redirect_stdout(io.StringIO()):
            answer, history = ns['run_react']('Find the code.', ns['read_sign'], ('trailhead', 'pond'))
        self.assertIsNone(answer)
        self.assertEqual(len(history), 5)
        self.assertIn('Return one JSON action', client.calls[1][0])
        self.assertIn('No sign at that stop', client.calls[3][0])
        self.assertIn('Read the required evidence', history[-1]['observation']['error'])

    def test_start_guard_withholds_the_destination_code_until_trailhead(self):
        client = Client([
            self.step('look_up', 'pond'), self.step('look_up', 'trailhead'),
            self.step('look_up', 'pond'), self.step('finish', 'LILY'),
        ])
        ns = run_cells(self.cells, client)
        self.assertIn('Start by looking up trailhead.', client.calls[1][0])
        self.assertNotIn('LILY', client.calls[1][0])
        self.assertIn('Visit the pond', client.calls[2][0])
        self.assertIn('LILY', client.calls[3][0])
        self.assertEqual(ns['answer'], 'LILY')

    def test_one_input_changes_the_expected_route_and_code(self):
        client = Client([
            self.step('look_up', 'trailhead'), self.step('look_up', 'lookout'), self.step('finish', 'SKY'),
        ])
        cells = [self.cells[0].replace('destination = "pond"', 'destination = "lookout"'), *self.cells[1:]]
        ns = run_cells(cells, client)
        self.assertEqual(ns['answer'], 'SKY')
        self.assertIn('Visit the lookout', client.calls[1][0])


if __name__ == '__main__':
    unittest.main()

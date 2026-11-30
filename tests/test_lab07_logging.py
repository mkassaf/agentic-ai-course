"""Check the evidence links in the saved locker traces."""
import contextlib
import io
import json
import os
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class Lab07LoggingTests(unittest.TestCase):
    def test_logs_evidence_and_preserves_old_facts_when_a_rule_joins(self):
        lesson = json.loads((ROOT / 'lessons/07_observe_trace_swap.json').read_text())
        cells = [cell['source'] for cell in lesson['cells']
                 if cell['type'] == 'code' and not cell.get('optional')]
        replies = iter([
            '{"option":"large","claim":"The box is 35 cm.","cites":["box","large"]}',
            'Plain text rather than a proposal object.',
            '{"option":"small","claim":"The box is 25 cm.","cites":["box","small"]}',
            '{"option":"large","claim":"Unknown evidence.","cites":[{}]}',
        ])
        ns = {'ask': lambda prompt: next(replies)}
        original_cwd = os.getcwd()
        with tempfile.TemporaryDirectory() as directory:
            try:
                os.chdir(directory)
                with contextlib.redirect_stdout(io.StringIO()):
                    for source in cells:
                        exec(source, ns)
                self.assertEqual(ns['decision']['kind'], 'escalation')
                first = ns['decision']
                ns['CASE']['box'] = 25
                with contextlib.redirect_stdout(io.StringIO()) as output:
                    for source in cells[3:6]:
                        exec(source, ns)
                    ns['show_trace'](first['trace_id'])
                self.assertIn('35 cm.', output.getvalue())
                self.assertIn("'width_cm': 35", output.getvalue())
                self.assertIn("'width_cm': 25", output.getvalue())
                self.assertEqual(ns['decision']['option'], 'small')
                self.assertEqual(len(ns['accepted']), 2)
                self.assertTrue(any(message['sender'] == 'Rulebook' for message in ns['accepted']))

                messages = [json.loads(line) for line in ns['log_path'].read_text().splitlines()]
                by_id = {message['id']: message for message in messages}
                self.assertEqual(len(by_id), len(messages))
                self.assertTrue(all('time' in message for message in messages))
                self.assertEqual(sum(m['kind'] == 'rejected' for m in messages), 2)
                outcomes = [m for m in messages if m['kind'] in {'decision', 'escalation'}]
                self.assertEqual(len(outcomes), 2)
                self.assertNotEqual(outcomes[0]['trace_id'], outcomes[1]['trace_id'])
                for outcome in outcomes:
                    for proposal_id in outcome['cites']:
                        proposal = by_id[proposal_id]
                        self.assertEqual(proposal['trace_id'], outcome['trace_id'])
                        for fact_id in proposal['cites']:
                            fact = by_id[fact_id]
                            self.assertEqual(fact['kind'], 'fact')
                            self.assertEqual(fact['trace_id'], outcome['trace_id'])
                first_log = ns['log_path']
                recorded = first_log.read_text()
                with contextlib.redirect_stdout(io.StringIO()):
                    exec(cells[1], ns)
                self.assertNotEqual(ns['log_path'], first_log)
                self.assertEqual(first_log.read_text(), recorded)
            finally:
                os.chdir(original_cwd)


if __name__ == '__main__':
    unittest.main()

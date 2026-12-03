"""Exercise the tool examples using predictable model responses."""
import contextlib
import io
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


def code_cells(slug):
    lesson = json.loads((ROOT / 'lessons' / f'{slug}.json').read_text())
    return [cell['source'] for cell in lesson['cells'] if cell['type'] == 'code']


class Client:
    def __init__(self, replies):
        self.replies = iter(replies)
        self.prompts = []

    def ask(self, prompt, **kwargs):
        self.prompts.append(prompt)
        return next(self.replies)


class SimpleToolExamples(unittest.TestCase):
    def test_weather_and_time_tools(self):
        from unittest.mock import patch
        response = io.BytesIO(b'{"current": {"temperature_2m": 18.5, "time": "2026-01-01T12:00"}}')
        output = io.StringIO()
        with patch('urllib.request.urlopen', return_value=response), contextlib.redirect_stdout(output):
            ns = {}
            exec(code_cells('04_why_tools')[1], ns)
        self.assertIn('18.5 °C', output.getvalue())
        self.assertIn('2026-01-01T12:00', output.getvalue())
        self.assertIn('Rome:', ns['get_time']())

    def test_model_selection_dispatches_only_known_tools(self):
        client = Client(['get_weather', 'get_time'])
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            exec(code_cells('04_why_tools')[2], {'client': client,
                 'get_weather': lambda: '18 °C', 'get_time': lambda: '12:00'})
        self.assertIn('Tool result: 18 °C', output.getvalue())
        self.assertIn('Tool result: 12:00', output.getvalue())
        self.assertIn('get_weather: Get the current temperature', client.prompts[0])
        client = Client(['unknown', 'get_time'])
        with contextlib.redirect_stdout(output):
            exec(code_cells('04_why_tools')[2], {'client': client,
                 'get_weather': lambda: self.fail('unexpected call'), 'get_time': lambda: '12:00'})
        self.assertIn('Unknown tool; nothing was called.', output.getvalue())

    def test_langgraph_executes_requested_tool(self):
        from unittest.mock import patch
        from langchain_core.messages import AIMessage
        class FakeModel:
            def __init__(self, **kwargs): pass
            def bind_tools(self, tools):
                self.tools = tools
                return self
            def invoke(self, question):
                self_test.assertIn('local date and time', self.tools[1].description)
                name = 'weather_in_rome' if 'temperature' in question else 'time_in_rome'
                return AIMessage(content='', tool_calls=[{'name': name, 'args': {}, 'id': '1'}])
        self_test = self
        output = io.StringIO()
        with patch('langchain_openai.ChatOpenAI', FakeModel), contextlib.redirect_stdout(output):
            exec(code_cells('04_why_tools')[3], {
                'get_weather': lambda: '18 °C', 'get_time': lambda: '12:00',
                'questions': ['current temperature?', 'current time?'],
                'settings': {'model': 'fake', 'base_url': 'https://example.com'}, 'key': 'fake'})
        self.assertIn('Tool result: 18 °C', output.getvalue())
        self.assertIn('Tool result: 12:00', output.getvalue())

    def test_langgraph_react_feeds_tool_results_to_model(self):
        from unittest.mock import patch
        from langchain_core.messages import AIMessage, ToolMessage
        observations = []
        class FakeModel:
            def __init__(self, **kwargs): pass
            def bind_tools(self, tools): return self
            def invoke(self, messages):
                if isinstance(messages[-1], ToolMessage):
                    observations.append(messages[-1].content)
                    return AIMessage(content="Answer based on observation")
                name = 'weather_in_rome' if 'temperature' in messages[0].content else 'time_in_rome'
                return AIMessage(content='', tool_calls=[{'name': name, 'args': {}, 'id': '1'}])
        response = io.BytesIO(b'{"current":{"temperature_2m":18.5,"time":"2026-01-01T12:00"}}')
        output = io.StringIO()
        with patch('langchain_openai.ChatOpenAI', FakeModel), \
             patch('urllib.request.urlopen', return_value=response), contextlib.redirect_stdout(output):
            exec(code_cells('05_react_agent')[3], {
                'settings': {'model': 'fake', 'base_url': 'https://example.com'}, 'key': 'fake'})
        self.assertEqual(len(observations), 2)
        self.assertIn('18.5 °C', observations[0])
        self.assertIn('Rome:', observations[1])
        self.assertEqual(output.getvalue().count('Answer based on observation'), 2)

    def test_react_passes_observations_to_next_turn(self):
        client = Client(['{"action":"check_attraction"}', '{"action":"find_alternative"}',
                         '{"action":"finish","answer":"Visit the museum"}'])
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            exec(code_cells('05_react_agent')[2], {'client': client})
        self.assertIn('Answer: Visit the museum', out.getvalue())
        self.assertIn('SIMULATED: Colosseum temporarily closed', client.prompts[1])
        self.assertIn('SIMULATED: an indoor museum is available', client.prompts[2])

    def test_open_attraction_observation_reaches_walking_choice(self):
        code = code_cells('05_react_agent')[2].replace(
            'colosseum_status = "temporarily closed"', 'colosseum_status = "open"')
        client = Client(['{"action":"check_attraction"}', '{"action":"check_walk"}',
                         '{"action":"finish","answer":"Walk there"}'])
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            exec(code, {'client': client})
        self.assertIn('SIMULATED: Colosseum open', client.prompts[1])
        self.assertIn('SIMULATED: a walking route to the Colosseum is available', client.prompts[2])
        self.assertIn('Answer: Walk there', out.getvalue())

    def test_react_stops_after_four_turns(self):
        client = Client(['{"action":"check_attraction"}'] * 4)
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            exec(code_cells('05_react_agent')[2], {'client': client})
        self.assertIn('Stopped after four turns.', out.getvalue())


if __name__ == '__main__':
    unittest.main()

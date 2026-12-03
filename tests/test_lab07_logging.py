"""Check the Python trace and the LangGraph tool handoff in Lab 07."""
import contextlib
from functools import partial
import io
import json
from pathlib import Path
import unittest
from unittest.mock import patch

import httpx
from langchain_openai import ChatOpenAI

ROOT = Path(__file__).resolve().parents[1]


def trace_cells():
    lesson = json.loads((ROOT / 'lessons/07_observe_trace_swap.json').read_text())
    return [cell['source'] for cell in lesson['cells']
            if cell['type'] == 'code' and not cell.get('optional')]


class Lab07TracingTests(unittest.TestCase):
    def test_python_trace_checks_small_before_large(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            exec(trace_cells()[0], {})
        self.assertEqual(output.getvalue().splitlines(), [
            'Input: box width 35 cm',
            'Check small (30 cm): too narrow',
            'Check large (50 cm): fits',
            'Answer: large',
        ])

    def test_langgraph_returns_tool_data_to_second_model_call(self):
        calls = []
        result_text = 'Choose the large locker at 50 cm.'

        def respond(request):
            body = json.loads(request.content)
            calls.append(body)
            if len(calls) == 1:
                message = {'role': 'assistant', 'content': None, 'tool_calls': [{
                    'id': 'call_widths', 'type': 'function',
                    'function': {'name': 'get_locker_widths', 'arguments': '{}'},
                }]}
                finish_reason = 'tool_calls'
            else:
                message = {'role': 'assistant', 'content': result_text}
                finish_reason = 'stop'
            return httpx.Response(200, json={
                'id': f'chat-{len(calls)}', 'model': 'model-for-test', 'created': 0,
                'object': 'chat.completion',
                'choices': [{'index': 0, 'message': message, 'finish_reason': finish_reason}],
            })

        output = io.StringIO()
        namespace = {
            'settings': {'model': 'model-for-test', 'base_url': 'https://example.test/v1'},
            'key': 'test-key',
        }
        with httpx.Client(transport=httpx.MockTransport(respond)) as http_client:
            with patch('langchain_openai.ChatOpenAI', partial(ChatOpenAI, http_client=http_client)):
                with contextlib.redirect_stdout(output):
                    for source in trace_cells():
                        exec(source, namespace)

        self.assertEqual(len(calls), 2)
        self.assertEqual(calls[0]['tool_choice']['function']['name'], 'get_locker_widths')
        self.assertNotIn('tools', calls[1])
        messages = calls[1]['messages']
        self.assertEqual([msg['role'] for msg in messages], ['user', 'assistant', 'tool'])
        self.assertEqual(messages[-1]['tool_call_id'], messages[-2]['tool_calls'][0]['id'])
        self.assertEqual(json.loads(messages[-1]['content']), {'small': 30, 'large': 50})
        trace = output.getvalue()
        self.assertLess(trace.index('request_sizes:'), trace.index('lookup:'))
        self.assertLess(trace.index('lookup:'), trace.index(f'answer: {result_text}'))

    def test_langsmith_cell_traces_after_a_stale_env_read(self):
        """Step 2 runs untraced first and caches that env read; configure() in the optional cell must still trace."""
        import os
        from langsmith import Client, configure, utils as ls_utils
        lesson = json.loads((ROOT / 'lessons/07_observe_trace_swap.json').read_text())
        optional = [cell['source'] for cell in lesson['cells']
                    if cell['type'] == 'code' and cell.get('optional')][0]
        saved_env = {k: os.environ.pop(k, None) for k in
                     ('LANGSMITH_TRACING', 'LANGCHAIN_TRACING_V2',
                      'LANGSMITH_API_URL', 'LANGSMITH_ENDPOINT')}
        os.environ['LANGSMITH_API_URL'] = 'http://127.0.0.1:9'
        os.environ['LANGSMITH_ENDPOINT'] = 'http://127.0.0.1:9'
        ls_utils.get_env_var.cache_clear()

        calls = []

        def respond(request):
            body = json.loads(request.content)
            calls.append(body)
            if len(calls) % 2 == 1:
                message = {'role': 'assistant', 'content': None, 'tool_calls': [{
                    'id': f'call-{len(calls)}', 'type': 'function',
                    'function': {'name': 'get_locker_widths', 'arguments': '{}'},
                }]}
                finish_reason = 'tool_calls'
            else:
                message = {'role': 'assistant', 'content': 'Choose the large locker at 50 cm.'}
                finish_reason = 'stop'
            return httpx.Response(200, json={
                'id': f'chat-{len(calls)}', 'model': 'model-for-test', 'created': 0,
                'object': 'chat.completion',
                'choices': [{'index': 0, 'message': message, 'finish_reason': finish_reason}],
            })

        traced = []

        def spy_create_run(self_client, name, inputs, run_type, *, project_name=None, **kwargs):
            traced.append(name)

        namespace = {'settings': {'model': 'model-for-test', 'base_url': 'https://example.test/v1'},
                     'key': 'test-key', 'secret': lambda name: 'fake-langsmith-key'}
        with httpx.Client(transport=httpx.MockTransport(respond)) as http_client:
            with patch('langchain_openai.ChatOpenAI', partial(ChatOpenAI, http_client=http_client)), \
                 patch.object(Client, 'create_run', spy_create_run), \
                 patch.object(Client, '_post_batch_ingest_runs', lambda self, body, **k: httpx.Response(200, json={})), \
                 patch.object(Client, 'request_with_retries', lambda *a, **k: httpx.Response(200, json={})):
                try:
                    with contextlib.redirect_stdout(io.StringIO()):
                        for source in trace_cells():
                            exec(source, namespace)
                    self.assertFalse(ls_utils.tracing_is_enabled())
                    self.assertEqual(traced, [])
                    with contextlib.redirect_stdout(io.StringIO()):
                        exec(optional, namespace)
                    self.assertTrue(traced, 'optional LangSmith cell produced no trace')
                finally:
                    configure(enabled=False)
                    for key, value in saved_env.items():
                        if value is None:
                            os.environ.pop(key, None)
                        else:
                            os.environ[key] = value
                    ls_utils.get_env_var.cache_clear()

"""Exercise the distributed immutable stdio declaration, without API credentials."""
import asyncio
import json
import os
from pathlib import Path
from mcp import Client
from mcp.client.stdio import StdioServerParameters

ROOT = Path(__file__).resolve().parents[1]

def content(result):
    for key in ('structured_content', 'structuredContent'):
        value = getattr(result, key, None)
        if isinstance(value, dict):
            return value
    for item in result.content:
        if getattr(item, 'type', None) == 'text':
            try:
                value = json.loads(item.text)
            except (ValueError, TypeError):
                continue
            if isinstance(value, dict):
                return value
    raise AssertionError('Expected structured JSON result')

def is_error(result):
    return bool(getattr(result, 'is_error', getattr(result, 'isError', False)))

async def main():
    config = json.loads((ROOT / 'mcp.json').read_text())['mcpServers']['socialmediascraper']
    env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_CONFIG_') and not any(word in k.upper() for word in ('TOKEN', 'KEY', 'SECRET', 'PASSWORD'))}
    env.update(config['env'])
    env['UV_PYTHON_DOWNLOADS'] = 'never'
    params = StdioServerParameters(command=config['command'], args=config['args'], env=env)
    async with Client(params) as client:
        tools = [tool.name for tool in (await client.list_tools()).tools]
        assert set(tools) == {'list_operations', 'describe_operation', 'preview_request', 'execute_request'}
        for name, args in [
            ('list_operations', {'search': 'youtube', 'platform': 'youtube', 'limit': 3}),
            ('describe_operation', {'operation_id': 'youtube_transcript'}),
        ]:
            result = await client.call_tool(name, args)
            assert not is_error(result), name
        result = await client.call_tool('preview_request', {
            'operation_id': 'youtube_transcript',
            'parameters': {'url': 'https://www.youtube.com/watch?v=jfKfPfyJRdk'},
            'idempotency_key': 'hermes-offline-preview-001',
        })
        assert not is_error(result)
        plan = content(result)
        missing = await client.call_tool('preview_request', {
            'operation_id': 'youtube_transcript', 'parameters': {},
            'idempotency_key': 'hermes-missing-input-001',
        })
        assert is_error(missing)
        refusal = await client.call_tool('execute_request', {
            'operation_id': 'youtube_transcript',
            'parameters': {'url': 'https://www.youtube.com/watch?v=jfKfPfyJRdk'},
            'idempotency_key': 'hermes-disabled-execute-001',
            'confirmed_estimated_usd': plan['estimated_usd'],
            'confirmed_price_version': plan['price_version'],
            'confirm_paid_request': True,
        })
        assert is_error(refusal) and 'disabled' in str(refusal).lower()
    print(json.dumps({'passed': True, 'tools': tools, 'offlineCalls': 3,
        'missingInputRefusal': True, 'defaultPaidRefusal': True,
        'apiCredentialsProvided': False, 'paidQueries': 0,
        'scope': 'Real MCP stdio protocol, not an LLM chat behavior test'}))

asyncio.run(main())

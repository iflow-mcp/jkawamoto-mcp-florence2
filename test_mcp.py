#!/usr/bin/env python3
import asyncio
import json
import subprocess

async def test_mcp():
    proc = await asyncio.create_subprocess_exec(
        '/usr/local/bin/python3', '-m', 'mcp_florence2',
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )
    
    # Initialize
    init_request = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "initialize",
        "params": {
            "protocolVersion": "2024-11-05",
            "capabilities": {},
            "clientInfo": {"name": "test", "version": "1.0"}
        }
    }
    
    proc.stdin.write((json.dumps(init_request) + '\n').encode())
    await proc.stdin.drain()
    
    # Read response
    response_line = await proc.stdout.readline()
    print("Initialize response:", response_line.decode())
    
    # Send initialized notification
    initialized = {
        "jsonrpc": "2.0",
        "method": "notifications/initialized"
    }
    proc.stdin.write((json.dumps(initialized) + '\n').encode())
    await proc.stdin.drain()
    
    # List tools
    list_tools_request = {
        "jsonrpc": "2.0",
        "id": 2,
        "method": "tools/list"
    }
    proc.stdin.write((json.dumps(list_tools_request) + '\n').encode())
    await proc.stdin.drain()
    
    # Read response
    response_line = await proc.stdout.readline()
    print("Tools list response:", response_line.decode())
    
    # Cleanup
    proc.terminate()
    await proc.wait()

asyncio.run(test_mcp())
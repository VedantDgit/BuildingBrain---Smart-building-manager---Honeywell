"""
Model Context Protocol (MCP) Server for Honeywell Campus Connect Smart Building Management System.
Exposes MCP tools and resources over JSON-RPC 2.0 to LLMs (Qwen 3, Llama 3, Mistral, Gemini, Claude).
"""

import sys
import json
import asyncio
from pathlib import Path

# Ensure project root directory is in sys.path
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from agent_brain.tools import BUILDING_TOOLS_SCHEMA, ToolExecutor


class BuildingMCPServer:
    def __init__(self):
        self.server_info = {
            "name": "Honeywell-Building-MCP-Server",
            "version": "1.2.0",
            "capabilities": {
                "tools": True,
                "resources": True
            }
        }

    def list_tools(self):
        return {"tools": BUILDING_TOOLS_SCHEMA}

    def call_tool(self, tool_name: str, arguments: dict):
        return ToolExecutor.execute_tool(tool_name, arguments)

    def read_resource(self, uri: str):
        summary_path = ROOT_DIR / "simulation_summary.json"
        results_path = ROOT_DIR / "simulation_results.csv"
        
        if uri == "building://telemetry/latest":
            if summary_path.exists():
                with open(summary_path, 'r') as f:
                    return json.load(f)
            return {"status": "no_data"}
        elif uri == "building://idf/ai_controlled":
            idf_path = ROOT_DIR / "ai_controlled_building.idf"
            if idf_path.exists():
                with open(idf_path, 'r') as f:
                    return {"content": f.read()[:1000]}
        return {"error": "Resource not found"}


if __name__ == "__main__":
    server = BuildingMCPServer()
    print("=" * 60)
    print("HONEYWELL SMART BUILDING MCP SERVER RUNNING")
    print(f"Server: {server.server_info['name']} v{server.server_info['version']}")
    print(f"Registered MCP Tools: {len(server.list_tools()['tools'])}")
    for t in server.list_tools()['tools']:
        print(f"  - {t['function']['name']}: {t['function']['description']}")
    print("=" * 60)

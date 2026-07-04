"""
mcp/pathfinder_mcp_server.py
==============================
PATHFINDER AI - MCP Server
Exposes all 7 agents as MCP tools for Antigravity IDE.

SECURITY: No data persisted. Each call is stateless. PII never logged.
"""

import asyncio
import sys
import os

# Identify directories
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)

# Save original path and temporarily remove local folders to force importing external 'mcp' library
saved_path = list(sys.path)
sys.path = [p for p in sys.path if p and os.path.abspath(p) not in (current_dir, parent_dir)]

# Clear 'mcp' module if it was partially loaded as the local folder
if 'mcp' in sys.modules:
    del sys.modules['mcp']

from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp import types

# Restore sys.path and add parent_dir to import project modules like 'agents' and 'core'
sys.path = saved_path
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

from agents.agent1_discovery import DiscoveryAgent
from agents.agent2_reality_check import RealityCheckAgent
from agents.agent3_skill_gap import SkillGapAgent
from agents.agent4_learning_path import LearningPathAgent
from agents.agent5_portfolio import PortfolioBuilderAgent
from agents.agent6_resume import ResumeAgent
from agents.agent7_planb import PlanBAgent

app = Server("pathfinder-ai")

agents = {
    "discovery":     DiscoveryAgent(),
    "reality_check": RealityCheckAgent(),
    "skill_gap":     SkillGapAgent(),
    "learning_path": LearningPathAgent(),
    "portfolio":     PortfolioBuilderAgent(),
    "resume":        ResumeAgent(),
    "plan_b":        PlanBAgent(),
}

@app.list_tools()
async def list_tools() -> list[types.Tool]:
    return [
        types.Tool(
            name="run_full_pathfinder",
            description="Run all 7 PATHFINDER agents - complete career guidance in one shot",
            inputSchema={
                "type": "object",
                "properties": {
                    "profile": {
                        "type": "object",
                        "description": "Student profile",
                        "properties": {
                            "branch":              {"type": "string"},
                            "year":                {"type": "string"},
                            "cgpa":                {"type": "string"},
                            "college_tier":        {"type": "string"},
                            "known_languages":     {"type": "string"},
                            "known_tools":         {"type": "string"},
                            "projects_done":       {"type": "string"},
                            "interest_domains":    {"type": "string"},
                            "target_role":         {"type": "string"},
                            "target_companies":    {"type": "string"},
                            "months_to_placement": {"type": "string"},
                            "hours_per_day":       {"type": "string"},
                            "biggest_fear":        {"type": "string"},
                        }
                    }
                },
                "required": ["profile"]
            }
        ),
    ]

@app.call_tool()
async def call_tool(name: str, arguments: dict) -> list[types.TextContent]:
    profile = arguments.get("profile", {})
    context = {"profile": profile, "results": {}}
    try:
        if name == "run_full_pathfinder":
            sequence = [
                ("discovery",     agents["discovery"]),
                ("reality_check", agents["reality_check"]),
                ("skill_gap",     agents["skill_gap"]),
                ("learning_path", agents["learning_path"]),
                ("portfolio",     agents["portfolio"]),
                ("resume",        agents["resume"]),
                ("plan_b",        agents["plan_b"]),
            ]
            full_output = "# PATHFINDER AI - Complete Career Report\n\n"
            for key, agent in sequence:
                result = await agent.run(context)
                context["results"][key] = result
                full_output += f"\n{result}\n\n{'═'*50}\n"
            return [types.TextContent(type="text", text=full_output)]
    except Exception as e:
        return [types.TextContent(type="text", text=f"Error: {str(e)}")]

async def main():
    async with stdio_server() as (read_stream, write_stream):
        await app.run(read_stream, write_stream, app.create_initialization_options())

if __name__ == "__main__":
    asyncio.run(main())

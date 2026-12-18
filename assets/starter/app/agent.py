"""The agent: instructions, tools and the answer shape.

MODEL picks the model, for example `anthropic:claude-sonnet-5-5` or `openai:gpt-5`.
With no MODEL set, a built-in test model answers, so the app and its tests run offline
with no API key and no cost.
"""
import os
from pathlib import Path

from pydantic_ai import Agent
from pydantic_ai.models.test import TestModel

from .schemas import Answer
from .search import search_notes

INSTRUCTIONS = """You answer questions using the team's notes.
Call search_notes first. Answer only from what the notes say.
If the notes do not cover the question, say so and set confident to false.
List the note names you used in sources."""


def build_agent() -> Agent[None, Answer]:
    model = os.getenv("MODEL") or TestModel()
    toolsets = []
    if os.getenv("ENABLE_MCP") == "1":
        # Connects to the MCP server in mcp_server.py over stdio and adds its tools.
        from pydantic_ai.mcp import MCPToolset
        toolsets.append(MCPToolset(Path(__file__).resolve().parent.parent / "mcp_server.py"))

    agent = Agent(model, output_type=Answer, instructions=INSTRUCTIONS, toolsets=toolsets, name="notes_agent")

    @agent.tool_plain
    def search_notes_tool(query: str) -> list[dict]:
        """Search the team's notes. Returns the best matching notes with their names."""
        return search_notes(query)

    return agent


agent = build_agent()

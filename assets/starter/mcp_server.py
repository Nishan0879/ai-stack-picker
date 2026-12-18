"""A tiny MCP server (MCP Python SDK 2.x: FastMCP was renamed MCPServer).

Any MCP client can use these tools: this app (ENABLE_MCP=1), Claude, Cursor and others.
Run it alone with: python mcp_server.py
"""
from pathlib import Path

from mcp.server.mcpserver import MCPServer

NOTES = Path(__file__).resolve().parent / "data" / "notes"
server = MCPServer("notes")


@server.tool()
def list_notes() -> list[str]:
    """List the names of all notes."""
    return sorted(p.stem for p in NOTES.glob("*.md"))


@server.tool()
def read_note(name: str) -> str:
    """Read one note by name."""
    path = NOTES / f"{name}.md"
    if not path.resolve().is_relative_to(NOTES.resolve()) or not path.exists():
        return f"No note called {name}."
    return path.read_text(encoding="utf-8")


if __name__ == "__main__":
    server.run()

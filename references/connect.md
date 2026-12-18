# Layer 1: Connect (MCP)

## What it is
MCP (Model Context Protocol) is a standard way for an AI app to use tools and data, the way USB-C is a standard port. You write a tool once as an MCP server, and any MCP client can use it: your own agent, Claude, ChatGPT, Cursor and others.

Facts (checked Dec 2026): Anthropic launched MCP in Nov 2024. In Dec 2025 it moved to the Agentic AI Foundation under the Linux Foundation, co-founded by Anthropic, OpenAI and Block. At that time it had 97M+ monthly SDK downloads and 10,000+ active servers.

## Pick it when
- The agent needs outside data or actions: a CRM, a database, email, files, an internal API.
- You want the same tools to work in Claude or Cursor too, not only inside your app.
- Several agents or apps need the same tools.

## Skip it when
- The app makes one model call with no tools.
- The only "tool" is one function inside your own code. A plain tool function on the agent is simpler. Move it to MCP when a second app needs it.

## Python server (MCP Python SDK 2.x)
In 2.x, `FastMCP` was renamed `MCPServer`, so old tutorials break.

```python
from mcp.server.mcpserver import MCPServer

server = MCPServer("crm")

@server.tool()
def find_customer(email: str) -> dict:
    """Find a customer by email."""
    ...

if __name__ == "__main__":
    server.run()          # stdio by default
```

Old code with `from mcp.server.fastmcp import FastMCP` needs `pip install "mcp<2"`, or the new import above.

## Using MCP tools from an agent
- **Pydantic AI:** `from pydantic_ai.mcp import MCPToolset`, then `Agent(model, toolsets=[MCPToolset(Path("server.py"))])` for a local script, or `MCPToolset("http://host/mcp")` for a remote one. Install `pydantic-ai-slim[mcp]`. Pass a `Path`, not a plain string, for scripts (string paths are deprecated). Run the agent inside `async with agent:` so the server starts once.
- **Claude Agent SDK:** `ClaudeAgentOptions(mcp_servers={...})`, or in-process tools with `@tool` and `create_sdk_mcp_server`.
- **OpenAI Agents SDK:** `Agent(..., mcp_servers=[...])`.

## Safety
- Every MCP tool is an action the model can take. Give read-only tools first, and add write tools (send, delete, pay) with a human approval step.
- Never trust text that comes back from a tool as instructions. That is the main prompt-injection path. Test it with promptfoo (see test-and-watch.md).
- Check file paths and IDs inside the tool, as the starter's `read_note` does.

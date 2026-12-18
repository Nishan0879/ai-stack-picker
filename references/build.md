# Layer 2: Build (the agent)

Pick ONE framework. Two agent frameworks in one app means two ways to call tools, two tracing setups and twice the upgrade pain.

## Quick picker

| Situation | Pick |
|---|---|
| Most apps: answer questions, call a few tools, return clean data | Pydantic AI |
| Long multi-step work with files, shell, code or the web (coding, research, ops agents) | Claude Agent SDK |
| One triage agent handing work to specialist agents, OpenAI-first, or voice | OpenAI Agents SDK |
| A working app with 50+ real examples where prompt quality is the problem | add DSPy on top |
| TypeScript | Vercel AI SDK or the TypeScript versions of the Claude Agent SDK / OpenAI Agents SDK, with the MCP TypeScript SDK |

## Pydantic AI (default)
Made by the Pydantic team (the data checker inside FastAPI and the official OpenAI and Anthropic Python libraries). V1 came out Sep 2025 and V2 in Jun 2026. Checked with 2.82.

Why it's the default: you declare the exact answer shape, and every reply is checked against it. It works with Anthropic, OpenAI, Google and local models, and it has a built-in `TestModel`, so tests run offline for free.

```python
from pydantic import BaseModel
from pydantic_ai import Agent

class Answer(BaseModel):
    answer: str
    confident: bool

agent = Agent("anthropic:claude-sonnet-5-5", output_type=Answer,
              instructions="Answer from the notes only.")

@agent.tool_plain
def search_notes(query: str) -> list[dict]:
    """Search the notes."""
    ...

result = agent.run_sync("How long do refunds take?")
print(result.output)          # an Answer, already checked
```

Gotchas: use `output_type`, not the old `result_type`; read `result.output`, not `result.data`. A startup banner prints unless `PYDANTIC_AI_NO_BANNER=1`.

## Claude Agent SDK
It's the same harness that runs Claude Code, opened up to build any agent. It was renamed from "Claude Code SDK" (package `claude-agent-sdk`). It handles the agent loop, built-in tools (files, shell, web), permissions, sessions and context limits. Checked with 0.2.

```python
import asyncio
from claude_agent_sdk import query, ClaudeAgentOptions

async def main():
    options = ClaudeAgentOptions(
        system_prompt="You are a research assistant.",
        allowed_tools=["Read", "Grep", "WebSearch"],
        max_turns=20,
        max_budget_usd=1.0,
    )
    async for message in query(prompt="Summarize the docs folder", options=options):
        print(message)

asyncio.run(main())
```

Custom tools: decorate an async function with `@tool(name, description, input_schema)`, then put it in `create_sdk_mcp_server(name, tools=[...])` and pass that in `mcp_servers`. Set `max_budget_usd` and `max_turns`, because long agents can spend a lot. Use `permission_mode` and `allowed_tools` to limit what it can touch.

Pick it over Pydantic AI when the agent must work for many steps on its own, especially with files or code. Skip it for simple question-and-answer apps.

## OpenAI Agents SDK
OpenAI released it in Mar 2025 as the production version of its Swarm experiment. It has 4 parts: agents, handoffs, guardrails and tools, plus built-in tracing. It also works with other providers' models. Checked with 0.27.

```python
from agents import Agent, Runner, function_tool

@function_tool
def refund_status(order_id: str) -> str:
    """Look up a refund."""
    ...

refunds = Agent(name="Refunds", instructions="Handle refunds.", tools=[refund_status])
billing = Agent(name="Billing", instructions="Handle invoices.")
triage = Agent(name="Triage", instructions="Send each request to the right agent.",
               handoffs=[refunds, billing])

print(Runner.run_sync(triage, "Where is my refund for order 123?").final_output)
```

## DSPy (later)
From Stanford NLP (3.5 as of Dec 2026). You write Python modules and give examples of good answers, and its optimizers (for example `dspy.MIPROv2`, `dspy.GEPA`) tune the prompts for you. When you switch models, you rerun the tuning instead of rewriting prompts.

Add it when you have a working app, a metric for "good answer" and 50+ real examples. Before that it adds work without paying back.

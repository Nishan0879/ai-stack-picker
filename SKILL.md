---
name: ai-stack-picker
description: Picks the right tools for an AI app or AI agent, layer by layer (connect, build, test and watch, ship and scale), explains each choice in plain English, and writes a tested starter project (FastAPI, Pydantic AI, MCP, promptfoo, Langfuse). Use it whenever someone wants to build an AI app, chatbot, agent or AI feature and asks what to use, which framework or SDK to pick, how to structure it, how to start, or which of MCP, Claude Agent SDK, OpenAI Agents SDK, Pydantic AI, DSPy, promptfoo, Langfuse, pgvector, FastAPI, Unsloth, Ray or Modal they need, even if they never say "stack".
---

# AI Stack Picker

Help someone go from "I want to build an AI thing" to a stack they understand and a starter project that runs. Most people either copy a huge tool list and never ship, or pick tools by hype. Your job is to pick the fewest tools that do the job, say plainly why each one is there, and say what can wait.

Every AI app has 4 layers. Think in layers, not brand names, because the names change fast and the layers don't:

| Layer | Job | Default tools |
|---|---|---|
| 1. Connect | Let the AI use tools and data | MCP |
| 2. Build | The agent itself | Pydantic AI, Claude Agent SDK, OpenAI Agents SDK, DSPy |
| 3. Test and watch | Prove it works, see what it does live, search your own data | promptfoo, Langfuse, pgvector |
| 4. Ship and scale | Put it behind an API and run it | FastAPI, Unsloth, Ray, Modal |

## Workflow

### 1. Understand the app

Find out these things. Take them from the conversation when you can:

- **What it does**, in one sentence, and who uses it.
- **Data and tools** it needs: their documents, a database, email, a CRM, the web, files, code.
- **How much it acts on its own**: one answer per question, a few tool calls, or long multi-step work.
- **Language**: Python or TypeScript. The starter project is Python.
- **Model preference** and any limits: budget, privacy, must run on their own hardware.
- **Stage**: idea, prototype, or already has real users.

Ask at most 3 short questions, and only about things that would change the stack. If they are not there to answer, pick sensible defaults and state each assumption in one line. A wrong guess is cheap to fix here, and a long interview loses people.

### 2. Pick a tool for each layer

Read the reference file for a layer when you need its details, gotchas or code:
`references/connect.md`, `references/build.md`, `references/test-and-watch.md`, `references/ship-and-scale.md`.

The core rules:

- **Connect.** Use MCP when the app needs outside tools or data, or when other AI apps (Claude, Cursor, ChatGPT) should be able to use your tools. Skip it for a single model call with no tools.
- **Build.** Pick one agent framework, never two:
  - **Pydantic AI** is the default. It gives typed, checked answers, works with any model, and stays simple.
  - **Claude Agent SDK** fits long multi-step work with files, shell or code (coding, research or ops agents), and the user is fine with Claude models.
  - **OpenAI Agents SDK** fits a triage agent handing work to specialist agents, OpenAI-first teams, or voice.
  - **DSPy** comes later. Add it only when there are 50+ real examples of good answers and prompt quality is the problem.
- **Test and watch.**
  - **promptfoo** from day one, even with 10 tests, because it is the cheapest way to catch bad answers and prompt injection.
  - **Langfuse** as soon as anyone but the builder uses the app.
  - **pgvector** when answers need the user's own documents and they don't fit in the prompt. Under about 50 pages, plain keyword search or putting the text in the prompt is often enough.
- **Ship and scale.**
  - **FastAPI** for any Python app that other software or a website will call.
  - **Modal** when they need GPUs (open models, fine-tuning, batch jobs) without managing servers. Otherwise a normal host is cheaper and simpler.
  - **Unsloth** only with 500+ good examples and a clear reason (style, format, cost or privacy) after prompting and search have been tried.
  - **Ray** only when one machine is too slow.

Say no to a tool when it is overkill. Telling someone they don't need Ray yet is as useful as telling them what they do need.

If they use TypeScript, keep the same layers and use the TypeScript tools listed in `references/build.md`. Then skip the Python starter and give them the file layout and install commands instead.

### 3. Give them the Stack Card

Use this format so the choice is easy to read and share:

```
## Your stack: [app name in a few words]

[One sentence: what the app does and for whom.]

| Layer | Pick | Why, in plain words |
|---|---|---|
| Connect | ... | ... |
| Build | ... | ... |
| Test and watch | ... | ... |
| Ship and scale | ... | ... |

**Skip for now:** [tools they don't need yet, each with the signal that would mean "now you need it"]

**Assumptions:** [only if you made any]

**Cost to start:** [rough monthly cost: model usage, hosting, free tiers]
```

Keep each "why" to one sentence a beginner understands. Name the real problem it solves for this app, not a feature list.

### 4. Build the starter project

Do this when they want to start building, or when the request is clearly "help me build it". For a pure "what should I use" question, offer it in one line instead.

1. Copy `assets/starter/` into their project folder.
2. Adapt it to their app:
   - Edit the answer shape in `app/schemas.py`.
   - Rewrite the instructions in `app/agent.py`.
   - Replace `data/notes/` with their data, or point `app/search.py` at it.
   - Change the tools in `mcp_server.py` to their real source (CRM, database, files).
   - Rewrite `evals/promptfooconfig.yaml` with 5 to 10 questions their users will really ask, plus at least one prompt-injection test.
3. Remove what the Stack Card skipped. For example, delete `mcp_server.py` and the MCP lines if they don't need MCP.
4. Run `bash scripts/check.sh <project-folder>` and fix anything that fails. The tests use a built-in test model, so they run offline with no API key and no cost. Never show them a project that you haven't run.
5. Tell them the 3 commands to go live: set `MODEL` and the API key in `.env`, run `uvicorn app.main:app --reload`, then run promptfoo.

The starter is checked against these versions (Dec 2026): pydantic-ai 2.82, MCP Python SDK 2.3, FastAPI 0.168, Langfuse 5.3 and promptfoo 0.128. These libraries move fast. If an import fails, check the installed version's docs before changing code. The gotchas are listed in the reference files.

### 5. Give them the learning order

End with what to do next, in order, sized to their stage. The default order:

1. FastAPI and their agent framework: one small app with a clean API.
2. MCP: give it tools.
3. pgvector, only if they need search over their own data.
4. promptfoo and Langfuse: test it, then watch it live.
5. Later, only when a real limit shows up: DSPy, Unsloth, Ray, Modal.

## Style

Write for someone smart who is new to AI engineering. Use short sentences and plain words, and explain any term the first time with a few words in brackets. Give real numbers when you have them. Don't oversell: every tool here has a cost in setup and upkeep, so the best stack is the smallest one that works.

# AI starter

A small AI app with all 4 layers, ready to adapt:

| Layer | In this project |
|---|---|
| Connect | `mcp_server.py`, an MCP server any AI app can use |
| Build | `app/agent.py`, a Pydantic AI agent with checked answers |
| Test and watch | `tests/` (offline), `evals/promptfooconfig.yaml` (live), Langfuse tracing in `app/tracing.py` |
| Ship | `app/main.py`, a FastAPI API |

## Run it offline (no API key)
```
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
pytest -q
```
With no `MODEL` set, a built-in test model answers, so the tests are free and fast.

## Run it for real
1. Copy `env.example.txt` to `.env`, set `MODEL` and your API key, then load it (`set -a; . ./.env; set +a`).
2. Start the API: `uvicorn app.main:app --reload` and open http://localhost:8000/docs
3. Test it live: `npx promptfoo@latest eval -c evals/promptfooconfig.yaml`
4. Optional: set `ENABLE_MCP=1` to give the agent the MCP tools, and set the Langfuse keys to see every step.

## Make it yours
- Answer shape: `app/schemas.py`
- Instructions and tools: `app/agent.py`
- Your data: replace `data/notes/`, or swap `app/search.py` for pgvector
- Real tools: edit `mcp_server.py`
- Tests: write 5 to 10 real user questions in `evals/promptfooconfig.yaml`

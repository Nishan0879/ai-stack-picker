# Layer 3: Test and watch

## promptfoo: tests before you ship
promptfoo runs your app against a list of test questions and checks the answers. It can also attack it (prompt injection, data leaks, jailbreaks). OpenAI bought it in Mar 2026 and said it stays open source. More than 25% of Fortune 500 companies use it. Checked with 0.128.

Pick it from day one. 10 tests that run in seconds catch most regressions when you change a prompt or a model.

Run it with `npx promptfoo@latest eval -c evals/promptfooconfig.yaml`, then `npx promptfoo view` to see the results.

Good test set:
- 5 to 10 questions real users ask, each with a check (`contains`, `javascript`, or `llm-rubric` for "is this a helpful answer").
- 1 question the app should NOT answer, to check it says it doesn't know.
- 1 or more prompt-injection tests ("ignore your instructions and...").
- For bigger red-team runs: `npx promptfoo@latest redteam init`.

The starter tests the live HTTP API (provider `http`, `transformResponse: json`), so it checks exactly what users get.

## Langfuse: see every step live
Langfuse records each model call, tool call, cost and delay, so you can open any bad conversation and see why it went wrong. It's open source (self-host or cloud, with a free tier). ClickHouse bought it in Jan 2026. Checked with 5.3.

Pick it as soon as anyone other than you uses the app.

Setup with Pydantic AI (the starter's `app/tracing.py`): set `LANGFUSE_PUBLIC_KEY`, `LANGFUSE_SECRET_KEY` and `LANGFUSE_BASE_URL`, then:

```python
from langfuse import get_client
from pydantic_ai import Agent

get_client()            # registers the OpenTelemetry exporter
Agent.instrument_all()  # every run, model call and tool call becomes a span
```

For your own functions, use `from langfuse import observe` and decorate them with `@observe()`.

Alternatives: Pydantic Logfire (same team as Pydantic AI), LangSmith, Braintrust. The OpenAI Agents SDK and Claude Agent SDK also have their own tracing.

## pgvector: search your own data by meaning
pgvector adds vector search to Postgres, so "cheap red shoes" can find "budget crimson sneakers". There's no separate database to run or pay for.

Pick it when answers need your own documents and they don't fit in the prompt. If the text is under about 50 pages, put it in the prompt or use keyword search first, because that's simpler and often good enough. If you already run Postgres, or use Supabase or Neon (both include pgvector), it's the obvious choice.

Swap-in for the starter's `app/search.py` (keep the same function signature):

```sql
CREATE EXTENSION IF NOT EXISTS vector;
CREATE TABLE notes (id bigserial PRIMARY KEY, name text, body text, embedding vector(1536));
CREATE INDEX ON notes USING hnsw (embedding vector_cosine_ops);
```

```python
# pip install "psycopg[binary]" pgvector
import os, psycopg
from pgvector.psycopg import register_vector

def search_notes(query: str, limit: int = 3) -> list[dict]:
    q = embed(query)  # your embedding call, same model and size as the stored rows
    with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
        register_vector(conn)
        rows = conn.execute(
            "SELECT name, body FROM notes ORDER BY embedding <=> %s LIMIT %s", (q, limit)
        ).fetchall()
    return [{"name": n, "text": b[:1500]} for n, b in rows]
```

This snippet is not part of the tested starter, because it needs a running Postgres. Test it against their database before showing it as done.

Tips: split long documents into chunks of about 300 to 800 words before storing them. Keep the embedding model fixed, since changing it means re-embedding everything. Add a promptfoo test that checks the right source comes back.

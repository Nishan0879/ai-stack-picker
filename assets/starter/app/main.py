"""The API. Run it with: uvicorn app.main:app --reload"""
from fastapi import FastAPI

from .agent import agent
from .schemas import Answer, Question
from .tracing import setup_tracing

setup_tracing()
app = FastAPI(title="AI starter")


@app.get("/health")
def health() -> dict:
    return {"ok": True}


@app.post("/ask", response_model=Answer)
async def ask(q: Question) -> Answer:
    result = await agent.run(q.question)
    return result.output

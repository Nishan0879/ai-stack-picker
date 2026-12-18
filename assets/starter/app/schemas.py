"""The shapes your API accepts and returns. Pydantic checks every reply against them."""
from pydantic import BaseModel, Field


class Question(BaseModel):
    question: str = Field(min_length=1, max_length=2000)


class Answer(BaseModel):
    answer: str = Field(description="The reply, in plain words.")
    sources: list[str] = Field(default_factory=list, description="Note names the answer used.")
    confident: bool = Field(description="False when the notes did not cover the question.")

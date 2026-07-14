from pydantic import BaseModel
from typing import List


class Source(BaseModel):
    chunk_id: int
    text: str


class QuestionRequest(BaseModel):
    question: str


class QuestionResponse(BaseModel):
    answer: str
    status: str
    sources: List[Source]
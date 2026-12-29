from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class QueryIn(BaseModel):
    question: str = Field(min_length=3, max_length=1000)


class QueryOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    question: str
    answer: str
    created_at: datetime

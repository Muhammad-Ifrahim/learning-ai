from pydantic import BaseModel,Field
from typing import List,Optional
import uuid


class LessonRequest(BaseModel):
    grade: str = Field(...)
    subject: str = Field(...)
    topic: str = Field(...)
    difficulty: float = Field(..., ge=0.0, le=1.0)
    step_count: int = Field(...,ge=1, le=5)

    class Config:
        # This provides an example for the API documentation
        schema_extra = {
            "example": {
                "grade": "Year 4",
                "curriculum": "UK KS2", 
                "subject": "Science",
                "topic": "States of Matter",
                "difficulty": 0.6,
                "step_count": 3
            }
        }
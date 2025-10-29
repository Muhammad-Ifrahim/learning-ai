from pydantic import BaseModel,Field
from typing import List,Optional


class Resource(BaseModel):
    type: str  # e.g., "image", "pdf", "video"
    url: str

class SkillInfo(BaseModel):
    """Model for skill information"""
    name: str
    color: str

class LessonBlock(BaseModel):
    type: str
    skill: SkillInfo
    title: str
    steps: List[str]

class LessonResponse(BaseModel):
    lesson_id: str
    blocks: List[LessonBlock]
    metadata: dict

    class Config:
        schema_extra = {
            "example": {
                "lesson_id": "123e4567-e89b-12d3-a456-426614174000",
                "blocks": [
                    {
                        "type": "MapIt",
                        "skill": {"name": "Categorise", "color": "Blue"},
                        "title": "States of Matter Map",
                        "steps": [
                            "Students sort various materials into solids, liquids, gases",
                            "Create a visual map showing categories"
                        ],
                        "resources": [
                            {"type": "image", "url": "https://example.com/skill-cards/Blue/Categories.png"}
                        ]
                    }
                ],
                "metadata": {
                    "skills_used": ["Categorise (Blue)"],
                    "estimated_duration": "45 min", 
                    "difficulty": 0.6
                }
            }
        }
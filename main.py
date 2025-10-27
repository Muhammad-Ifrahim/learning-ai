from fastapi import FastAPI, HTTPException
import uvicorn
import logging

from pydantic import BaseModel
from typing import List
import uuid

app = FastAPI()

logger = logging.getLogger(__name__)

class LessonRequest(BaseModel):
    grade: str
    subject: str
    topic: str
    difficulty: float = 0.5

class LessonBlock(BaseModel):
    type: str
    skill: str
    title: str
    steps: List[str]

class LessonResponse(BaseModel):
    lesson_id: str
    blocks: List[LessonBlock]
    metadata: dict

# Mock data for testing
MOCK_SKILLS = {
    "Green": ["eliminate", "extract", "identify", "retrieve"],
    "Blue": ["categorise", "compare", "connect", "rank", "sequence"],
    "Yellow": ["amplify", "exemplify", "explain", "validate", "verify"],
    "Orange": ["adjective", "adverbs", "conjunction", "prepositions", "target vocabulary", "verbs"],
    "Red": ["combine", "complete", "designate", "elaborate", 
    "generalise", "generate questions", "hypothesis", "imagine", "infer", "integrate", "judge", "new perspective", "summarize"]
}

@app.get("/")
async def root():
    return {"message": "AI Lesson API is running"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "AI Lesson Planner"}

@app.post("/lessons_request", response_model=LessonResponse)
def generate_lesson(request: LessonRequest):
    try:
        # Validate difficulty range
        if not (0.0 <= request.difficulty <= 1.0):
            raise HTTPException(status_code=400, detail="Difficulty must be between 0.0 and 1.0")
       
        # Select skills based on difficulty (FIXED LOGIC)
        if request.difficulty < 0.2:
            skills = MOCK_SKILLS["Green"]
        elif request.difficulty < 0.4:
            skills = MOCK_SKILLS["Blue"]
        elif request.difficulty < 0.6:
            skills = MOCK_SKILLS["Yellow"]
        elif request.difficulty < 0.8:
            skills = MOCK_SKILLS["Orange"]
        else:
            skills = MOCK_SKILLS["Red"]

        blocks = []

        for i, skill in enumerate(skills[:3]):  # Take first 3 skills
            block = LessonBlock(
                type="Activity",
                skill=skill,
                title=f"{skill} Activity for {request.topic}",
                steps=[
                    f"Step 1: Introduce {request.topic}",
                    f"Step 2: Practice {skill} skill",
                    f"Step 3: Review and discuss outcomes"
                ]
            )
            blocks.append(block)

        return LessonResponse(
            lesson_id=str(uuid.uuid4()),  # Generate unique ID
            blocks=blocks,
            metadata={
                "skills_used": skills[:3],
                "estimated_duration": "45 minutes",
                "difficulty": request.difficulty,
                "grade": request.grade,
                "subject": request.subject,
                "topic": request.topic
            }
        )
        
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        raise HTTPException(status_code=500, detail="Internal Server Error")

# Run the app
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
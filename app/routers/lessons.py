from fastapi import APIRouter, HTTPException, BackgroundTasks
import uuid
import logging

from app.models.request_models import LessonRequest
from app.models.response_models import LessonResponse, LessonBlock, Resource,SkillInfo
from app.services.lesson_service import LessonService

# Set up logger
logger = logging.getLogger(__name__)

# Create router
router = APIRouter()

# Initialize service
lesson_service = LessonService()

@router.post("/lessons/generate", response_model=LessonResponse)
async def generate_lesson_plan(
    request: LessonRequest,
    background_tasks: BackgroundTasks
):
    
    try:
        logger.info(f"Generating lesson plan for topic: {request.topic}, grade: {request.grade}")
        
       
        lesson_id = str(uuid.uuid4())
        
       
        lesson_plan = await lesson_service.generate_lesson_plan(lesson_id, request)
        
        # Save in background (simple version)
       # background_tasks.add_task(lesson_service.save_lesson_plan, lesson_plan)
        
        #background_tasks.add_task(
         #   lesson_service.save_lesson_plan, 
          #  lesson_plan
        #)
        
        return lesson_plan
        
    except ValueError as e:
        logger.warning(f"Invalid request: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Error generating lesson plan: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.get("/lessons/{lesson_id}")
async def get_lesson_plan(lesson_id: str):
    """
    Get a previously generated lesson plan by ID
    """
    # For Phase 1, return a mock response
    # In later phases, this will fetch from database
    return {"message": f"Lesson plan {lesson_id} would be retrieved from database"}
import logging
from typing import List
import asyncio
import os
import random
from app.models.request_models import LessonRequest
from app.models.response_models import LessonResponse, LessonBlock, Resource, SkillInfo

logger = logging.getLogger(__name__)

class LessonService:
    """Service for generating and managing lesson plans"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.color_skills = self._load_simple_skills()
    
    def _load_simple_skills(self) -> dict:
        """Load just the simple color -> skills mapping"""
        try:
            # Get the path to our data folder
            current_dir = os.path.dirname(__file__)  # services folder
            project_root = os.path.dirname(os.path.dirname(current_dir))  # project root
            skills_path = os.path.join(project_root, 'data', 'color_skills.json')
            
            self.logger.info(f"Looking for skills file at: {skills_path}")
            
            # Check if file exists
            if not os.path.exists(skills_path):
                self.logger.warning("Skills file not found, using fallback data")
                return self._get_fallback_skills()
            
            with open(skills_path, 'r', encoding='utf-8') as f:
                skills_data = json.load(f)
            
            self.logger.info(f"Successfully loaded skills: {list(skills_data.keys())}")
            return skills_data
            
        except Exception as e:
            self.logger.error(f"Error loading skills: {e}")
            return self._get_fallback_skills()
    
    def _get_fallback_skills(self) -> dict:
        """Provide fallback skills if file loading fails"""
        return {
            "Green": ["identify", "retrieve", "extract", "eliminate"],
            "Blue": ["categorise", "compare", "connect", "rank", "sequence"],
            "Yellow": ["amplify", "exemplify", "explain", "validate", "verify"],
            "Orange": ["adjectives", "adverbs", "conjunction", "prepositions", "verbs"],
            "Red": ["combine", "complete", "hypothesis", "imagine", "infer", "summarize"]
        }
    

    async def generate_lesson_plan(self, lesson_id: str, request: LessonRequest) -> LessonResponse:
        """
        Generate a lesson plan based on the request parameters.
        For Phase 1, this returns mock data.
        """
        self.logger.info(f"Generating lesson plan {lesson_id} for {request.topic}")
        
         # Step 1: Choose which color categories to use based on difficulty
        colors_to_use = self._choose_colors_by_difficulty(request.difficulty)
        
        # Step 2: Pick specific skills from those colors
        selected_skills = self._pick_skills_from_colors(colors_to_use, request.step_count)
        
        # Step 3: Create simple lesson blocks
        blocks = self._create_simple_blocks(selected_skills, request.topic)
        
        # Step 4: Create response
        metadata = {
            "skills_used": [f"{skill} ({color})" for color, skill in selected_skills],
            "estimated_duration": f"{len(blocks) * 10} min",  # 10 minutes per activity
            "difficulty": request.difficulty,
            "grade": request.grade,
            "subject": request.subject
        }
        
        return LessonResponse(
            lesson_id=lesson_id,
            blocks=blocks,
            metadata=metadata
        )
    
    
    def _choose_colors_by_difficulty(self, difficulty: float) -> List[str]:

        if difficulty < 0.3:
            return ["Green", "Green", "Blue"]
        elif difficulty < 0.6:
            return ["Blue", "Yellow", "Blue", "Yellow"] 
        else:
            return ["Yellow", "Orange", "Red", "Yellow", "Red"]

    def _pick_skills_from_colors(self, colors: List[str], count: int) -> List[tuple]:

        selected = []

        for i in range(count):
            if i < len(colors):
                color = colors[i]

            if color in self.color_skills and self.color_skills[color]:
                skill = random.choice(self.color_skills[color])
                selected.append((color, skill))

        while len(selected) < count:
            random_color = random.choice(list(self.color_skills.key()))
            random_skill = random.choice(self.color_skills[random_color])
            selected.append((random_color, random_skill))
        
        return selected

    def _create_simple_blocks(self, selected_skills : list[tuple],  topic : str) -> List[LessonBlock]:

        blocks = []

        for color, skill_name in selected_skills:

            if color in ["Green", "Blue"]:
                block_type = "MapIt"
            elif color in ["Yellow", "Orange"]:
                block_type = "SayIt" 
            else:  # Red
                block_type = "BuildIt"

              # Simple steps that work for any skill
            steps = [
                f"Introduce the {skill_name} activity",
                f"Show examples related to {topic}",
                "Let students practice the skill",
                "Discuss what was learned"
            ]
            
            skill_info = SkillInfo(
                name=skill_name,
                color=color
            )

            block = LessonBlock(
                type=block_type,
                skill=skill_info,
                title=f"{topic} - {skill_name}",
                steps=steps,
                resources=[]  # No resources for now
            )
            blocks.append(block)

        return blocks
    

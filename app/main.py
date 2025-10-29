from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

# Import our routers (we'll create these next)
from app.routers import lessons
from app.utils.logger import setup_logging

setup_logging()
# Create the FastAPI application instance
app = FastAPI(
    title="AI Lesson Planner API",
    description="An AI-powered platform for generating structured lesson plans", 
    version="1.0.0"
)

# Add CORS middleware - this allows web browsers to call our API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, we'd restrict this to specific domains
    allow_credentials=True,
    allow_methods=["*"],   # Allow all HTTP methods (GET, POST, etc.)
    allow_headers=["*"],   # Allow all headers
)

# Include our lesson router
app.include_router(lessons.router, prefix="/api/v1", tags=["lessons"])

@app.get("/")
async def root():
    """Simple root endpoint to check if API is running"""
    return {"message": "AI Lesson Planner API is running!"}

@app.get("/health")
async def health_check():
    """Health check endpoint for monitoring"""
    return {"status": "healthy", "service": "AI Lesson Planner"}

# This allows us to run the app directly: python app/main.py
if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
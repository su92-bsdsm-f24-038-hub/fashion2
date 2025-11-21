import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi import FastAPI, HTTPException, BackgroundTasks, File, UploadFile, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import asyncio
from typing import Dict, Any, Optional
import base64
import os
from pathlib import Path

from config.settings import settings
from models.schemas import UserInput, RecommendationResponse, AsyncTaskStatus
from services.task_manager import task_manager

# Create FastAPI app
app = FastAPI(
    title="Fashion Recommendation System",
    description="AI-powered fashion recommendations with async processing",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create static directory if it doesn't exist
UPLOAD_DIR = Path("static/uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

# Mount static files directory (for images)
try:
    app.mount("/static", StaticFiles(directory="static"), name="static")
except RuntimeError:
    pass

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Fashion Recommendation System API",
        "version": "1.0.0",
        "docs": "/docs"
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "timestamp": "2025-09-24"}

@app.post("/upload-image")
async def upload_user_image(file: UploadFile = File(...)):
    """Upload user's photo for personalized recommendations"""
    try:
        # Validate file type
        if not file.content_type.startswith('image/'):
            raise HTTPException(status_code=400, detail="File must be an image")
        
        # Read and save file
        contents = await file.read()
        file_extension = file.filename.split('.')[-1]
        filename = f"user_{hash(contents)}_{file.filename}"
        file_path = UPLOAD_DIR / filename
        
        with open(file_path, 'wb') as f:
            f.write(contents)
        
        # Return the URL
        image_url = f"/static/uploads/{filename}"
        
        return {
            "success": True,
            "image_url": image_url,
            "filename": filename
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error uploading image: {str(e)}")

@app.post("/recommend", response_model=RecommendationResponse)
async def create_recommendation(user_input: UserInput):
    """
    Create a new fashion recommendation
    This endpoint processes the recommendation synchronously
    """
    try:
        # Create a task ID for tracking
        task_id = task_manager.create_task()
        
        # Process the recommendation
        result = await task_manager.process_recommendation(task_id, user_input)
        
        return result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing recommendation: {str(e)}")

@app.post("/recommend/async")
async def create_async_recommendation(user_input: UserInput, background_tasks: BackgroundTasks):
    """
    Create a new fashion recommendation asynchronously
    Returns task ID immediately, user can poll for results
    """
    try:
        # Create a task ID
        task_id = task_manager.create_task()
        
        # Add the processing task to background tasks
        background_tasks.add_task(task_manager.process_recommendation, task_id, user_input)
        
        return {
            "task_id": task_id,
            "status": "processing",
            "message": "Recommendation is being processed. Use the task_id to check status."
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error creating async recommendation: {str(e)}")

@app.get("/task/{task_id}", response_model=AsyncTaskStatus)
async def get_task_status(task_id: str):
    """Get the status of an async task"""
    task_status = task_manager.get_task_status(task_id)
    
    if not task_status:
        raise HTTPException(status_code=404, detail="Task not found")
    
    return task_status

@app.get("/task/{task_id}/result")
async def get_task_result(task_id: str):
    """Get the result of a completed task"""
    task_status = task_manager.get_task_status(task_id)
    
    if not task_status:
        raise HTTPException(status_code=404, detail="Task not found")
    
    if task_status.status == "pending" or task_status.status == "processing":
        return {"status": task_status.status, "message": "Task is still processing"}
    
    if task_status.status == "failed":
        raise HTTPException(status_code=500, detail=f"Task failed: {task_status.error}")
    
    if task_status.status == "completed" and task_status.result:
        return task_status.result
    
    raise HTTPException(status_code=404, detail="Task result not found")

@app.get("/styles")
async def get_style_options():
    """Get available style options for the frontend form"""
    from models.schemas import StylePreference, BodyShape, SkinTone, Gender
    
    return {
        "style_preferences": [style.value for style in StylePreference],
        "body_shapes": [shape.value for shape in BodyShape],
        "skin_tones": [tone.value for tone in SkinTone],
        "genders": [gender.value for gender in Gender]
    }

@app.delete("/task/{task_id}")
async def delete_task(task_id: str):
    """Delete a task and its results"""
    if task_id in task_manager.tasks:
        del task_manager.tasks[task_id]
        if task_id in task_manager.results:
            del task_manager.results[task_id]
        return {"message": "Task deleted successfully"}
    else:
        raise HTTPException(status_code=404, detail="Task not found")

# Startup event
@app.on_event("startup")
async def startup_event():
    """Initialize app on startup"""
    print("🚀 Fashion Recommendation System starting up...")
    print(f"📊 Debug mode: {settings.DEBUG}")
    print(f"🌐 Allowed origins: {settings.ALLOWED_ORIGINS}")

# Shutdown event  
@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup on shutdown"""
    print("👋 Fashion Recommendation System shutting down...")
    # Clean up any remaining tasks
    task_manager.cleanup_old_tasks(0)  # Clean all tasks on shutdown

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG
    )
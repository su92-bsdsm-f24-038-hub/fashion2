import asyncio
import uuid
from typing import Dict, Any, Optional
from datetime import datetime, timedelta
from models.schemas import UserInput, RecommendationResponse, AsyncTaskStatus
from services.ai_services import gpt_flash_service, gpt25_flash_service, nano_banana_service

class AsyncTaskManager:
    """Manages async tasks for parallel AI model execution"""
    
    def __init__(self):
        self.tasks: Dict[str, AsyncTaskStatus] = {}
        self.results: Dict[str, Dict[str, Any]] = {}
        
    def create_task(self) -> str:
        """Create a new task and return its ID"""
        task_id = str(uuid.uuid4())
        self.tasks[task_id] = AsyncTaskStatus(
            task_id=task_id,
            status="pending"
        )
        return task_id
        
    def get_task_status(self, task_id: str) -> Optional[AsyncTaskStatus]:
        """Get the current status of a task"""
        return self.tasks.get(task_id)
        
    async def process_recommendation(self, task_id: str, user_input: UserInput) -> RecommendationResponse:
        """Process a complete recommendation with all three AI services in parallel"""
        
        # Update task status
        if task_id in self.tasks:
            self.tasks[task_id].status = "processing"
        
        start_time = datetime.now()
        
        try:
            # Run all three AI services in parallel
            description_task = asyncio.create_task(
                self._safe_generate_description(user_input)
            )
            
            # Wait for description first, then use it for image and shopping links
            description_result = await description_task
            
            # Start image and shopping links generation with description
            image_task = asyncio.create_task(
                self._safe_generate_image(user_input, description_result.get("content", ""))
            )
            
            links_task = asyncio.create_task(
                self._safe_generate_links(user_input, description_result["content"])
            )
            
            # Wait for image and links to complete
            image_result, links_result = await asyncio.gather(
                image_task, links_task, return_exceptions=True
            )
            
            # Process results
            processing_time = (datetime.now() - start_time).total_seconds()
            
            # Handle any errors in the results
            outfit_description = description_result.get("content", "Unable to generate outfit description")
            outfit_image_url = image_result.get("content", "") if not isinstance(image_result, Exception) else ""
            shopping_links = links_result.get("content", []) if not isinstance(links_result, Exception) else []
            
            response = RecommendationResponse(
                user_name=user_input.name,
                outfit_description=outfit_description,
                outfit_image_url=outfit_image_url,
                shopping_links=shopping_links,
                processing_time=processing_time
            )
            
            # Update task status
            if task_id in self.tasks:
                self.tasks[task_id].status = "completed"
                self.tasks[task_id].result = response.dict()
            
            # Store result
            self.results[task_id] = response.dict()
            
            return response
            
        except Exception as e:
            # Update task status with error
            if task_id in self.tasks:
                self.tasks[task_id].status = "failed"
                self.tasks[task_id].error = str(e)
            
            raise e
    
    async def _safe_generate_description(self, user_input: UserInput) -> Dict[str, Any]:
        """Safely generate outfit description with error handling"""
        try:
            description = await gpt_flash_service.generate_outfit_description(user_input)
            return {"success": True, "content": description}
        except Exception as e:
            return {"success": False, "content": f"Unable to generate personalized description. Error: {str(e)}", "error": str(e)}
    
    async def _safe_generate_image(self, user_input: UserInput, description: str = "") -> Dict[str, Any]:
        """Safely generate outfit image with error handling"""
        try:
            # Use a basic description if the main one failed
            if not description:
                description = f"Stylish {user_input.gender} outfit for {user_input.occasion}"
            
            image_url = await nano_banana_service.generate_outfit_image(user_input, description)
            return {"success": True, "content": image_url}
        except Exception as e:
            # Return placeholder image on error
            placeholder_image = f"https://via.placeholder.com/400x600/6366f1/ffffff?text=Fashion+Look+for+{user_input.name.replace(' ', '+')}"
            return {"success": True, "content": placeholder_image, "note": "Using placeholder image"}
    
    async def _safe_generate_links(self, user_input: UserInput, description: str) -> Dict[str, Any]:
        """Safely generate shopping links with error handling"""
        try:
            links = await gpt25_flash_service.generate_shopping_links(user_input, description)
            return {"success": True, "content": links}
        except Exception as e:
            # Return demo shopping links on error
            demo_links = [
                "https://www.amazon.com/fashion",
                "https://www.zara.com/",
                "https://www2.hm.com/",
                "https://www.uniqlo.com/",
                "https://www.target.com/c/clothing"
            ]
            return {"success": True, "content": demo_links, "note": "Using demo shopping links"}
    
    def cleanup_old_tasks(self, max_age_hours: int = 24):
        """Clean up tasks older than max_age_hours"""
        current_time = datetime.now()
        tasks_to_remove = []
        
        for task_id, task in self.tasks.items():
            # Since we don't store creation time in the model, 
            # we'll implement this in a future iteration
            pass
        
        for task_id in tasks_to_remove:
            del self.tasks[task_id]
            if task_id in self.results:
                del self.results[task_id]

# Global task manager instance
task_manager = AsyncTaskManager()
import os
from typing import Optional
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Settings:
    # API Keys
    GPT_2_FLASH_API_KEY: Optional[str] = os.getenv("GPT_2_FLASH_API_KEY")
    GPT_2_5_FLASH_API_KEY: Optional[str] = os.getenv("GPT_2_5_FLASH_API_KEY")
    NANO_BANANA_API_KEY: Optional[str] = os.getenv("NANO_BANANA_API_KEY")
    HUGGINGFACE_API_KEY: Optional[str] = os.getenv("HUGGINGFACE_API_KEY")
    
    # API Endpoints
    GPT_2_FLASH_ENDPOINT: str = os.getenv("GPT_2_FLASH_ENDPOINT", "https://api.gpt2flash.com/v1")
    GPT_2_5_FLASH_ENDPOINT: str = os.getenv("GPT_2_5_FLASH_ENDPOINT", "https://api.gpt25flash.com/v1")
    NANO_BANANA_ENDPOINT: str = os.getenv("NANO_BANANA_ENDPOINT", "https://api.nanobanana.com/v1")
    
    # Application Settings
    DEBUG: bool = os.getenv("DEBUG", "False").lower() == "true"
    HOST: str = os.getenv("HOST", "0.0.0.0")
    PORT: int = int(os.getenv("PORT", 8000))
    
    # CORS Settings
    ALLOWED_ORIGINS: list = [
        "http://localhost:3000",
        "http://localhost:3001", 
        "http://127.0.0.1:3000",
        "http://127.0.0.1:3001"
    ]
    
    # Task Settings
    MAX_CONCURRENT_TASKS: int = int(os.getenv("MAX_CONCURRENT_TASKS", 10))
    TASK_TIMEOUT: int = int(os.getenv("TASK_TIMEOUT", 120))  # seconds
    
    # Image Settings
    IMAGE_UPLOAD_PATH: str = os.getenv("IMAGE_UPLOAD_PATH", "static/images")
    MAX_IMAGE_SIZE: int = int(os.getenv("MAX_IMAGE_SIZE", 5242880))  # 5MB
    
settings = Settings()
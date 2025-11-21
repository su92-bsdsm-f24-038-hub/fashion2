from pydantic import BaseModel, Field
from typing import List, Optional
from enum import Enum

class Gender(str, Enum):
    MALE = "male"
    FEMALE = "female"
    NON_BINARY = "non-binary"
    PREFER_NOT_TO_SAY = "prefer_not_to_say"

class BodyShape(str, Enum):
    PEAR = "pear"
    APPLE = "apple"
    HOURGLASS = "hourglass"
    RECTANGLE = "rectangle"
    INVERTED_TRIANGLE = "inverted_triangle"

class SkinTone(str, Enum):
    FAIR = "fair"
    LIGHT = "light"
    MEDIUM = "medium"
    OLIVE = "olive"
    DARK = "dark"
    DEEP = "deep"

class StylePreference(str, Enum):
    CASUAL = "casual"
    FORMAL = "formal"
    BUSINESS = "business"
    BOHEMIAN = "bohemian"
    MINIMALIST = "minimalist"
    VINTAGE = "vintage"
    TRENDY = "trendy"
    SPORTY = "sporty"

class UserInput(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    age: int = Field(..., ge=13, le=120)
    culture: str = Field(..., min_length=1, max_length=50)
    skin_tone: SkinTone
    style_preferences: List[StylePreference] = Field(..., min_items=1, max_items=3)
    body_shape: BodyShape
    budget: float = Field(..., gt=0, le=10000)
    occasion: str = Field(..., min_length=1, max_length=100)
    location: str = Field(..., min_length=1, max_length=100)
    function: str = Field(..., min_length=1, max_length=200)  # What the outfit is for
    gender: Gender
    user_image_url: Optional[str] = None  # URL or base64 of uploaded user image

class RecommendationResponse(BaseModel):
    user_name: str
    outfit_description: str
    outfit_image_url: str
    shopping_links: List[str]
    processing_time: Optional[float] = None
    
class AsyncTaskStatus(BaseModel):
    task_id: str
    status: str  # "pending", "processing", "completed", "failed"
    result: Optional[dict] = None
    error: Optional[str] = None
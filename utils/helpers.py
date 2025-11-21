import json
import re
from typing import List, Dict, Any, Optional
from datetime import datetime

def format_user_input_for_prompt(user_input) -> str:
    """Format user input into a readable string for AI prompts"""
    return f"""
    User Profile:
    - Name: {user_input.name}
    - Age: {user_input.age}
    - Culture: {user_input.culture}
    - Skin tone: {user_input.skin_tone}
    - Style preferences: {', '.join(user_input.style_preferences)}
    - Body shape: {user_input.body_shape}
    - Budget: ${user_input.budget}
    - Occasion: {user_input.occasion}
    - Location: {user_input.location}
    - Function: {user_input.function}
    - Gender: {user_input.gender}
    """

def extract_urls_from_text(text: str) -> List[str]:
    """Extract URLs from text using regex"""
    url_pattern = r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+'
    urls = re.findall(url_pattern, text)
    return urls

def validate_json_response(response_text: str) -> Optional[List[str]]:
    """Try to parse JSON response, return None if invalid"""
    try:
        data = json.loads(response_text)
        if isinstance(data, list):
            return [str(item) for item in data]
        elif isinstance(data, dict) and 'links' in data:
            return [str(link) for link in data['links']]
        return None
    except json.JSONDecodeError:
        return None

def sanitize_filename(filename: str) -> str:
    """Sanitize filename for safe file storage"""
    # Remove or replace invalid filename characters
    filename = re.sub(r'[<>:"/\\|?*]', '_', filename)
    # Limit length
    if len(filename) > 255:
        filename = filename[:255]
    return filename

def format_currency(amount: float, currency: str = "USD") -> str:
    """Format currency amount"""
    if currency == "USD":
        return f"${amount:,.2f}"
    else:
        return f"{amount:,.2f} {currency}"

def calculate_processing_time(start_time: datetime) -> float:
    """Calculate processing time in seconds"""
    return (datetime.now() - start_time).total_seconds()

def truncate_text(text: str, max_length: int = 300) -> str:
    """Truncate text to max_length with ellipsis"""
    if len(text) <= max_length:
        return text
    return text[:max_length-3] + "..."

def validate_url(url: str) -> bool:
    """Basic URL validation"""
    url_pattern = r'^https?:\/\/[^\s/$.?#].[^\s]*$'
    return bool(re.match(url_pattern, url))

def generate_task_id() -> str:
    """Generate a unique task ID"""
    import uuid
    return str(uuid.uuid4())

def create_error_response(error_message: str, task_id: str = None) -> Dict[str, Any]:
    """Create standardized error response"""
    response = {
        "success": False,
        "error": error_message,
        "timestamp": datetime.now().isoformat()
    }
    if task_id:
        response["task_id"] = task_id
    return response

def create_success_response(data: Any, task_id: str = None) -> Dict[str, Any]:
    """Create standardized success response"""
    response = {
        "success": True,
        "data": data,
        "timestamp": datetime.now().isoformat()
    }
    if task_id:
        response["task_id"] = task_id
    return response
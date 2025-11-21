import os
import sys
from pathlib import Path

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.settings import settings

print("🔑 API Key Debug Information")
print("=" * 60)
print(f"HUGGINGFACE_API_KEY: {settings.HUGGINGFACE_API_KEY}")
print(f"NANO_BANANA_API_KEY: {settings.NANO_BANANA_API_KEY}")
print(f"Key starts with 'hf_': {settings.HUGGINGFACE_API_KEY.startswith('hf_') if settings.HUGGINGFACE_API_KEY else 'N/A'}")
print(f"Key length: {len(settings.HUGGINGFACE_API_KEY) if settings.HUGGINGFACE_API_KEY else 0}")
print("=" * 60)

# Test Hugging Face API directly
print("\n🧪 Testing Hugging Face API directly...")
import requests

api_key = settings.HUGGINGFACE_API_KEY
# Try the serverless inference API endpoint
api_url = "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-xl-base-1.0"

print(f"Note: Testing with deprecated endpoint to check if API key is valid...")
print(f"Will need to find correct new endpoint format\n")

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

payload = {
    "inputs": "Professional full-body fashion photograph, photorealistic woman wearing casual trendy outfit",
    "parameters": {
        "negative_prompt": "cartoon, anime, drawing",
        "num_inference_steps": 30,
        "guidance_scale": 7.5,
        "width": 512,
        "height": 768
    }
}

try:
    print(f"Calling API: {api_url}")
    response = requests.post(api_url, headers=headers, json=payload, timeout=120)
    print(f"Response Status: {response.status_code}")
    print(f"Response Headers: {dict(response.headers)}")
    
    if response.status_code == 200:
        image_bytes = response.content
        print(f"✅ SUCCESS! Received {len(image_bytes)} bytes")
        
        # Try to save it
        output_path = Path("test_hf_output.png")
        with open(output_path, 'wb') as f:
            f.write(image_bytes)
        print(f"✅ Saved test image to: {output_path}")
    else:
        print(f"❌ Error Response:")
        print(response.text)
        
except Exception as e:
    print(f"❌ Exception: {str(e)}")
    import traceback
    traceback.print_exc()

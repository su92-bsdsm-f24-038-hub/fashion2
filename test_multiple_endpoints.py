import os
import sys
from pathlib import Path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.settings import settings
import requests

print("🧪 Testing Multiple Hugging Face Endpoints")
print("=" * 60)

api_key = settings.HUGGINGFACE_API_KEY
print(f"API Key: {api_key[:10]}...{api_key[-5:]}")

# Test different endpoints and models
test_configs = [
    {
        "name": "Stable Diffusion XL (Serverless)",
        "url": "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-xl-base-1.0"
    },
    {
        "name": "Stable Diffusion 2.1 (Serverless)",
        "url": "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-2-1"
    },
    {
        "name": "Realistic Vision (Serverless)",
        "url": "https://api-inference.huggingface.co/models/SG161222/Realistic_Vision_V6.0_B1_noVAE"
    }
]

headers = {
    "Authorization": f"Bearer {api_key}"
}

payload = {
    "inputs": "Professional fashion photograph of a woman wearing casual trendy outfit, photorealistic, studio lighting"
}

for config in test_configs:
    print(f"\n{'='*60}")
    print(f"Testing: {config['name']}")
    print(f"URL: {config['url']}")
    
    try:
        response = requests.post(
            config['url'],
            headers=headers,
            json=payload,
            timeout=30
        )
        
        print(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            image_bytes = response.content
            print(f"✅ SUCCESS! Received {len(image_bytes)} bytes")
            
            # Save test image
            filename = f"test_{config['name'].replace(' ', '_').replace('(', '').replace(')', '')}.png"
            with open(filename, 'wb') as f:
                f.write(image_bytes)
            print(f"Saved to: {filename}")
            break
            
        elif response.status_code == 503:
            error_data = response.json()
            print(f"⏳ Model Loading: {error_data.get('error', 'Model is loading...')}")
            estimated_time = error_data.get('estimated_time', 'unknown')
            print(f"Estimated time: {estimated_time}s")
            
        elif response.status_code == 410:
            print(f"❌ Endpoint Deprecated")
            error_data = response.json()
            print(f"Message: {error_data.get('error', 'N/A')}")
            
        else:
            print(f"❌ Error: {response.text[:200]}")
            
    except Exception as e:
        print(f"❌ Exception: {str(e)}")

print(f"\n{'='*60}")
print("Testing complete!")

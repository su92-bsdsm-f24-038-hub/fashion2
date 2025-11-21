import os
import sys
from pathlib import Path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.settings import settings
from huggingface_hub import InferenceClient

print("🧪 Testing Hugging Face with InferenceClient")
print("=" * 60)

api_key = settings.HUGGINGFACE_API_KEY
print(f"API Key: {api_key[:10]}...{api_key[-5:]}\n")

# Create client
client = InferenceClient(token=api_key)

prompt = "Professional full-body fashion photograph, photorealistic woman wearing casual trendy outfit, studio lighting, high quality"

print(f"Generating image with prompt:")
print(f"  {prompt}\n")

try:
    print("Calling Hugging Face InferenceClient...")
    
    # Use text_to_image method
    image = client.text_to_image(
        prompt=prompt,
        model="stabilityai/stable-diffusion-xl-base-1.0",
        negative_prompt="cartoon, anime, drawing, illustration",
        num_inference_steps=30,
        guidance_scale=7.5,
        width=512,
        height=768
    )
    
    print(f"✅ SUCCESS! Received image")
    print(f"Image type: {type(image)}")
    
    # Save the image
    output_path = "test_inference_client_output.png"
    image.save(output_path)
    print(f"✅ Saved to: {output_path}")
    print(f"File size: {os.path.getsize(output_path)} bytes")
    
except Exception as e:
    print(f"❌ Error: {str(e)}")
    import traceback
    traceback.print_exc()

print(f"\n{'='*60}")
print("Test complete!")

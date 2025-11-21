import requests
import json
import time

# Test data
test_request = {
    "name": "Test User",
    "age": 25,
    "culture": "Western",
    "skin_tone": "medium",
    "style_preferences": ["casual", "trendy"],
    "body_shape": "hourglass",
    "budget": 200.0,
    "occasion": "casual-outing",
    "location": "New York",
    "function": "everyday-wear",
    "gender": "female",
    "user_image_url": None
}

print("🔍 Testing Fashion AI Image Generation")
print("=" * 60)
print("\n📤 Sending recommendation request to backend...")
print(json.dumps(test_request, indent=2))

try:
    # Send request
    response = requests.post(
        "http://localhost:8000/recommend",
        json=test_request,
        timeout=180  # 3 minutes timeout for image generation
    )
    
    print(f"\n✅ Response Status: {response.status_code}")
    
    if response.status_code == 200:
        result = response.json()
        print("\n📊 Recommendation Result:")
        print(f"  User: {result.get('user_name', 'N/A')}")
        print(f"  Processing Time: {result.get('processing_time', 'N/A')} seconds")
        print(f"\n👗 Outfit Description:")
        print(f"  {result.get('outfit_description', 'N/A')[:200]}...")
        print(f"\n🖼️ Image URL:")
        print(f"  {result.get('outfit_image_url', 'N/A')}")
        print(f"\n🛒 Shopping Links ({len(result.get('shopping_links', []))}):")
        for i, link in enumerate(result.get('shopping_links', [])[:3], 1):
            print(f"  {i}. {link}")
        
        # Check if image is from Hugging Face (local) or fallback (external)
        image_url = result.get('outfit_image_url', '')
        if image_url.startswith('/static/generated/'):
            print(f"\n✅ SUCCESS: Image generated locally via Hugging Face!")
            print(f"   Full URL: http://localhost:8000{image_url}")
        elif 'unsplash' in image_url or 'placeholder' in image_url:
            print(f"\n⚠️ WARNING: Using fallback image (not Hugging Face)")
            print(f"   This may indicate an API error or missing API key")
        else:
            print(f"\n❓ UNKNOWN: Image URL format not recognized")
    else:
        print(f"\n❌ Error: {response.status_code}")
        print(response.text)
        
except requests.exceptions.Timeout:
    print("\n⏱️ Request timed out (>180s). Image generation may be taking too long.")
except requests.exceptions.ConnectionError:
    print("\n❌ Connection Error: Could not connect to backend at http://localhost:8000")
except Exception as e:
    print(f"\n❌ Unexpected error: {str(e)}")

print("\n" + "=" * 60)
print("Test complete!")

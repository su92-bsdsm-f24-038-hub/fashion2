import requests
import json
from pathlib import Path

print("🧪 Testing Fashion AI with Photo Upload")
print("=" * 60)

# First, we need a test image - create a simple one or use existing
# For this test, let's assume you have a photo ready
test_image_path = input("Enter path to your photo (or press Enter to skip): ").strip()

image_url = None

if test_image_path and Path(test_image_path).exists():
    print(f"\n📸 Uploading photo: {test_image_path}")
    
    try:
        with open(test_image_path, 'rb') as f:
            files = {'file': (Path(test_image_path).name, f, 'image/jpeg')}
            response = requests.post(
                "http://localhost:8000/upload-image",
                files=files,
                timeout=30
            )
        
        if response.status_code == 200:
            result = response.json()
            image_url = result.get('image_url')
            print(f"✅ Photo uploaded: {image_url}")
        else:
            print(f"❌ Upload failed: {response.status_code}")
            print(response.text)
    except Exception as e:
        print(f"❌ Upload error: {str(e)}")
else:
    print("\nℹ️  No photo provided - will generate generic model")

# Now create recommendation with or without photo
test_request = {
    "name": "Alex",
    "age": 28,
    "culture": "Western",
    "skin_tone": "medium",
    "style_preferences": ["casual", "trendy"],
    "body_shape": "hourglass",
    "budget": 250.0,
    "occasion": "casual-outing",
    "location": "Los Angeles",
    "function": "everyday-wear",
    "gender": "female",
    "user_image_url": image_url
}

print("\n📤 Sending recommendation request...")
if image_url:
    print(f"   🎯 WITH user photo: {image_url}")
else:
    print(f"   🎯 WITHOUT user photo (generic model)")

print(json.dumps(test_request, indent=2))

try:
    response = requests.post(
        "http://localhost:8000/recommend",
        json=test_request,
        timeout=180
    )
    
    print(f"\n✅ Response Status: {response.status_code}")
    
    if response.status_code == 200:
        result = response.json()
        print(f"\n📊 Recommendation Result:")
        print(f"  User: {result.get('user_name')}")
        print(f"  Processing Time: {result.get('processing_time'):.2f} seconds")
        
        print(f"\n👗 Outfit Description:")
        desc = result.get('outfit_description', '')
        print(f"  {desc[:300]}...")
        
        image_result_url = result.get('outfit_image_url', '')
        print(f"\n🖼️  Generated Image URL:")
        print(f"  {image_result_url}")
        
        if image_url and '/personalized' in image_result_url:
            print(f"\n✅ SUCCESS: Image generated using YOUR uploaded photo!")
            print(f"   The outfit should be on the same person from your photo")
        elif image_url:
            print(f"\n⚠️  Used uploaded photo but may have fallen back to generic")
        else:
            print(f"\n✅ Generated with generic model (no photo provided)")
        
        print(f"\n🔗 View the image:")
        print(f"   http://localhost:8000{image_result_url}")
        
        print(f"\n🛒 Shopping Links ({len(result.get('shopping_links', []))}):")
        for i, link in enumerate(result.get('shopping_links', [])[:3], 1):
            print(f"  {i}. {link}")
    else:
        print(f"\n❌ Error: {response.status_code}")
        print(response.text)
        
except requests.exceptions.Timeout:
    print("\n⏱️  Request timed out. Image generation takes ~15-20 seconds with photo.")
except Exception as e:
    print(f"\n❌ Error: {str(e)}")

print("\n" + "=" * 60)
print("Test complete!")
print("\nTIP: Open the image URL in your browser to see the result!")

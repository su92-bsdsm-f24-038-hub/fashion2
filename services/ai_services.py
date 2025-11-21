import asyncio
import aiohttp
import json
from typing import Dict, Any
from config.settings import settings
from models.schemas import UserInput
from huggingface_hub import InferenceClient
import io
from PIL import Image
from pathlib import Path

class GPTFlashService:
    """Service for integrating with GPT 2.0 Flash for outfit description generation"""
    
    def __init__(self):
        self.api_key = settings.GPT_2_FLASH_API_KEY
        self.endpoint = settings.GPT_2_FLASH_ENDPOINT
        
    async def generate_outfit_description(self, user_input: UserInput) -> str:
        """Generate personalized outfit description based on user input"""
        
        # Check if API key is available
        if not self.api_key or self.api_key == "your_gpt_2_flash_api_key_here":
            # Return mock response for demo
            return self._generate_mock_description(user_input)
        
        # Create the system prompt with user context
        system_prompt = f"""
        You are an AI Fashion Recommendation Assistant.
        Generate a detailed, personalized outfit description for the following user:
        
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
        
        RULES:
        - Keep recommendations culturally relevant and body-type friendly
        - Respect the user's budget constraints
        - Consider the occasion and location appropriately
        - Make it personal and engaging
        - Include specific clothing items, colors, and styling tips
        - Keep description detailed but concise (150-300 words)
        """
        
        try:
            async with aiohttp.ClientSession() as session:
                headers = {
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json"
                }
                
                payload = {
                    "model": "gpt-2-flash",
                    "messages": [
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": f"Create a personalized outfit recommendation for {user_input.name}."}
                    ],
                    "max_tokens": 500,
                    "temperature": 0.7
                }
                
                async with session.post(
                    f"{self.endpoint}/chat/completions",
                    headers=headers,
                    json=payload,
                    timeout=30
                ) as response:
                    if response.status == 200:
                        result = await response.json()
                        return result["choices"][0]["message"]["content"].strip()
                    else:
                        error_text = await response.text()
                        raise Exception(f"GPT 2.0 Flash API error: {response.status} - {error_text}")
                        
        except asyncio.TimeoutError:
            raise Exception("GPT 2.0 Flash API timeout")
        except Exception as e:
            # Fallback to mock response on any error
            return self._generate_mock_description(user_input)
    
    def _generate_mock_description(self, user_input: UserInput) -> str:
        """Generate a mock outfit description for demo purposes"""
        style_text = ' and '.join(user_input.style_preferences)
        
        descriptions = {
            'casual': f"For {user_input.name}, I recommend a relaxed yet put-together look perfect for {user_input.occasion}. Consider a comfortable pair of well-fitted jeans in a classic wash, paired with a soft cotton t-shirt or lightweight sweater in a color that complements your {user_input.skin_tone} skin tone. Layer with a denim jacket or cardigan for versatility. Complete the look with clean white sneakers or comfortable loafers.",
            
            'formal': f"Hello {user_input.name}! For your {user_input.occasion}, I suggest an elegant formal ensemble. A well-tailored blazer in navy or charcoal would work beautifully with your {user_input.body_shape} figure. Pair it with dress pants or a sleek skirt, and a crisp button-down shirt. Choose accessories that reflect your {user_input.culture} heritage while staying within your ${user_input.budget} budget.",
            
            'business': f"Perfect professional attire for {user_input.name}! Given your {user_input.style_preferences} preferences, I recommend a sharp business look. A structured blazer in a neutral tone, paired with tailored trousers or a pencil skirt. Add a silk blouse or professional shirt, and finish with classic pumps or oxford shoes. This ensemble works great in {user_input.location} and suits your {user_input.age}-year-old professional image."
        }
        
        # Choose description based on primary style preference
        primary_style = user_input.style_preferences[0] if user_input.style_preferences else 'casual'
        base_description = descriptions.get(primary_style, descriptions['casual'])
        
        return f"{base_description} This look embraces your {style_text} aesthetic while being culturally appropriate and perfect for {user_input.function}. The color palette will beautifully complement your {user_input.skin_tone} complexion."


class GPT25FlashService:
    """Service for integrating with GPT 2.5 Flash for shopping link generation"""
    
    def __init__(self):
        self.api_key = settings.GPT_2_5_FLASH_API_KEY
        self.endpoint = settings.GPT_2_5_FLASH_ENDPOINT
        
    async def generate_shopping_links(self, user_input: UserInput, outfit_description: str) -> list[str]:
        """Generate real-time shopping links for recommended items"""
        
        # Check if API key is available
        if not self.api_key or self.api_key == "your_gpt_2_5_flash_api_key_here":
            # Return mock shopping links for demo
            return self._generate_mock_shopping_links(user_input)
        
        system_prompt = f"""
        You are a shopping assistant that finds real, functional shopping links for fashion items.
        Based on the user profile and outfit description, provide 5-8 specific shopping links.
        
        User Profile:
        - Budget: ${user_input.budget}
        - Location: {user_input.location}
        - Gender: {user_input.gender}
        - Style preferences: {', '.join(user_input.style_preferences)}
        
        Outfit Description:
        {outfit_description}
        
        REQUIREMENTS:
        - Provide real, working shopping links from popular retailers
        - Stay within the user's budget range
        - Include a mix of items (tops, bottoms, shoes, accessories)
        - Consider user's location for appropriate retailers
        - Links must be functional and current
        - Return as a JSON array of strings
        """
        
        try:
            async with aiohttp.ClientSession() as session:
                headers = {
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json"
                }
                
                payload = {
                    "model": "gpt-2.5-flash",
                    "messages": [
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": "Generate shopping links for the outfit items."}
                    ],
                    "max_tokens": 800,
                    "temperature": 0.3
                }
                
                async with session.post(
                    f"{self.endpoint}/chat/completions",
                    headers=headers,
                    json=payload,
                    timeout=30
                ) as response:
                    if response.status == 200:
                        result = await response.json()
                        content = result["choices"][0]["message"]["content"].strip()
                        
                        # Try to parse as JSON, fallback to basic parsing if needed
                        try:
                            links = json.loads(content)
                            if isinstance(links, list):
                                return links
                        except json.JSONDecodeError:
                            # Fallback: extract URLs from text
                            import re
                            urls = re.findall(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+', content)
                            return urls[:8] if urls else []
                        
                        return []
                    else:
                        error_text = await response.text()
                        raise Exception(f"GPT 2.5 Flash API error: {response.status} - {error_text}")
                        
        except asyncio.TimeoutError:
            raise Exception("GPT 2.5 Flash API timeout")
        except Exception as e:
            # Fallback to mock links on any error
            return self._generate_mock_shopping_links(user_input)
    
    def _generate_mock_shopping_links(self, user_input: UserInput) -> list[str]:
        """Generate mock shopping links for demo purposes"""
        budget_category = "budget" if user_input.budget < 200 else "mid" if user_input.budget < 500 else "premium"
        
        mock_links = [
            "https://www.amazon.com/fashion/clothing",
            "https://www.zara.com/us/en/",
            "https://www2.hm.com/en_us/index.html",
            "https://www.uniqlo.com/us/en/",
            "https://www.target.com/c/clothing/-/N-5xsxf",
            "https://www.nordstrom.com/",
            "https://www.asos.com/us/",
            "https://www.gap.com/"
        ]
        
        # Return 5-6 links based on budget and preferences
        return mock_links[:6] if user_input.budget > 300 else mock_links[:4]


class NanoBananaImageService:
    """Service for integrating with Hugging Face Image Model for outfit image generation"""
    
    def __init__(self):
        self.api_key = settings.HUGGINGFACE_API_KEY or settings.NANO_BANANA_API_KEY
        
    async def generate_outfit_image(self, user_input: UserInput, outfit_description: str) -> str:
        """Generate realistic outfit image based on user's photo and description"""
        
        # Check if Hugging Face API key is available
        if not self.api_key or self.api_key in ["your_nano_banana_api_key_here", "your_huggingface_api_key_here"]:
            print("Using mock image - no valid API key")
            return self._generate_mock_image_url(user_input)
        
        # Generate photorealistic fashion image
        print(f"Generating outfit image with Hugging Face API...")
        return await self._generate_realistic_outfit(user_input, outfit_description)
    
    async def _generate_realistic_outfit(self, user_input: UserInput, outfit_description: str) -> str:
        """Generate photorealistic outfit image using Stable Diffusion XL via InferenceClient"""
        
        # Build enhanced prompt
        prompt = f"""Professional full-body fashion photograph showing person wearing {outfit_description}.
{user_input.gender} person, {user_input.age} years old, {user_input.skin_tone} skin tone, {user_input.body_shape} body type.
{', '.join(user_input.style_preferences)} style fashion, {user_input.occasion} occasion.
{user_input.culture} cultural aesthetic, high-end fashion photography, studio lighting, clean background.
Ultra detailed, sharp focus, 8K quality, professional modeling, realistic fabric textures, proper clothing fit."""
        
        negative_prompt = "cartoon, anime, drawing, illustration, painting, sketch, 3d render, cgi, fake, unrealistic, distorted, deformed, bad anatomy, ugly face, blurry, low quality, cropped, watermark, text, multiple people, duplicated face"
        
        try:
            # Check if user uploaded a photo - use image-to-image if they did
            if user_input.user_image_url:
                print(f"Using uploaded photo for image-to-image generation...")
                return await self._generate_from_user_photo(user_input, prompt, negative_prompt)
            else:
                print(f"No user photo - generating from text prompt...")
                return await self._generate_from_text(prompt, negative_prompt)
                        
        except Exception as e:
            print(f"Image generation error: {str(e)}")
            import traceback
            traceback.print_exc()
            return self._generate_mock_image_url(user_input)
    
    async def _generate_from_user_photo(self, user_input: UserInput, prompt: str, negative_prompt: str) -> str:
        """Generate outfit image based on user's uploaded photo using image-to-image"""
        try:
            # Load the user's uploaded image
            user_image_path = Path(f".{user_input.user_image_url}")
            print(f"Loading user photo from: {user_image_path}")
            
            if not user_image_path.exists():
                print(f"User photo not found, falling back to text-to-image")
                return await self._generate_from_text(prompt, negative_prompt)
            
            user_image = Image.open(user_image_path)
            print(f"User photo loaded: {user_image.size}")
            
            # Resize if needed (keep aspect ratio, max 768 height)
            max_height = 768
            if user_image.height > max_height:
                ratio = max_height / user_image.height
                new_width = int(user_image.width * ratio)
                user_image = user_image.resize((new_width, max_height), Image.Resampling.LANCZOS)
                print(f"Resized to: {user_image.size}")
            
            # Use image-to-image with lower strength to preserve face
            loop = asyncio.get_event_loop()
            print(f"Calling image-to-image API...")
            
            # Use image-to-image to transform the user's photo
            generated_image = await loop.run_in_executor(
                None,
                lambda: InferenceClient(token=self.api_key).image_to_image(
                    image=user_image,
                    prompt=prompt,
                    model="stabilityai/stable-diffusion-xl-refiner-1.0",
                    negative_prompt=negative_prompt,
                    num_inference_steps=30,
                    guidance_scale=7.5,
                    strength=0.45  # Lower strength preserves more of original photo (face)
                )
            )
            
            print(f"✅ Image-to-image generation successful!")
            
            # Convert to bytes and save
            img_byte_arr = io.BytesIO()
            generated_image.save(img_byte_arr, format='PNG')
            image_bytes = img_byte_arr.getvalue()
            
            print(f"Image size: {len(image_bytes)} bytes")
            
            saved_url = await self._save_generated_image(image_bytes, "outfit_personalized")
            print(f"Image saved to: {saved_url}")
            return saved_url
            
        except Exception as e:
            print(f"Image-to-image error: {str(e)}, falling back to text-to-image")
            import traceback
            traceback.print_exc()
            return await self._generate_from_text(prompt, negative_prompt)
    
    async def _generate_from_text(self, prompt: str, negative_prompt: str) -> str:
        """Generate outfit image from text prompt only"""
        loop = asyncio.get_event_loop()
        
        image = await loop.run_in_executor(
            None,
            lambda: InferenceClient(token=self.api_key).text_to_image(
                prompt=prompt,
                model="stabilityai/stable-diffusion-xl-base-1.0",
                negative_prompt=negative_prompt,
                num_inference_steps=30,
                guidance_scale=7.5,
                width=512,
                height=768
            )
        )
        
        print(f"✅ Text-to-image generation successful!")
        
        # Convert PIL Image to bytes
        img_byte_arr = io.BytesIO()
        image.save(img_byte_arr, format='PNG')
        image_bytes = img_byte_arr.getvalue()
        
        print(f"Image size: {len(image_bytes)} bytes")
        
        # Save the image
        saved_url = await self._save_generated_image(image_bytes, "outfit_generated")
        print(f"Image saved to: {saved_url}")
        return saved_url
    
    async def _save_generated_image(self, image_bytes: bytes, prefix: str) -> str:
        """Save generated image to static folder"""
        try:
            from pathlib import Path
            import hashlib
            
            static_dir = Path("static/generated")
            static_dir.mkdir(parents=True, exist_ok=True)
            
            image_hash = hashlib.md5(image_bytes).hexdigest()[:12]
            filename = f"{prefix}_{image_hash}.png"
            filepath = static_dir / filename
            
            with open(filepath, 'wb') as f:
                f.write(image_bytes)
            
            print(f"Image saved successfully: {filepath}")
            return f"/static/generated/{filename}"
        except Exception as e:
            print(f"Error saving generated image: {str(e)}")
            import traceback
            traceback.print_exc()
            return ""
    
    def _generate_mock_image_url(self, user_input: UserInput) -> str:
        """Generate a mock image URL for demo purposes"""
        style = user_input.style_preferences[0] if user_input.style_preferences else 'casual'
        gender_term = "man" if user_input.gender == "male" else "woman" if user_input.gender == "female" else "person"
        # Use Unsplash for realistic fashion photos
        return f"https://source.unsplash.com/512x768/?fashion,{style},{gender_term},model"


# Service instances
gpt_flash_service = GPTFlashService()
gpt25_flash_service = GPT25FlashService()
nano_banana_service = NanoBananaImageService()
# Fashion Recommendation System - Async Flow

An AI-powered fashion recommendation system that provides personalized outfit suggestions with real-time shopping links and generated images.

## Features

- **Personalized Recommendations**: Uses user details (age, culture, skin tone, style preferences, etc.)
- **Async Processing**: Parallel AI model execution for faster response times
- **Multi-AI Integration**:
  - GPT 2.0 Flash for outfit description generation
  - Nano Banana Image Model for outfit image generation
  - GPT 2.5 Flash for real-time shopping link generation
- **Interactive UI**: Modern frontend with loading animations and card-based results

## Architecture

```
fashion.ai/
├── frontend/           # React/Vue.js frontend
├── backend/            # FastAPI backend
├── services/           # AI model integration services
├── models/             # Data models and schemas
├── utils/              # Helper functions
└── config/             # Configuration files
```

## User Input Fields

- Name
- Age
- Culture
- Skin tone
- Style quiz preferences
- Body shape
- Budget
- Occasion
- Location
- Function
- Gender

## API Response Format

```json
{
  "user_name": "string",
  "outfit_description": "string",
  "outfit_image_url": "string",
  "shopping_links": ["array of links"]
}
```

## Getting Started

1. Install dependencies: `pip install -r requirements.txt`
2. Set up environment variables in `.env`
3. Run backend: `uvicorn backend.main:app --reload`
4. Run frontend: `npm start`
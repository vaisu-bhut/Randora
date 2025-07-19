# Randora - AI-Powered Travel Planner

An intelligent travel planning application that uses AI to create personalized travel itineraries with cultural intelligence and inclusivity features.

## Features

- **AI-Powered Planning**: Uses Google Gemini and Anthropic Claude for intelligent itinerary generation
- **Cultural Intelligence**: Integrates with QLoo API for cultural affinity data
- **Inclusivity Features**: Special considerations for LGBTQ+ and neurodivergent travelers
- **Review Integration**: Attaches real reviews from Google Places API *(temporarily disabled)*
- **Serendipity Engine**: Optional AI-powered discovery of unexpected experiences

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Environment Variables

Create a `.env` file in the root directory with the following variables:

```env
# QLoo API Key - Get from https://qloo.com/
QLOO_API_KEY=your_qloo_api_key_here

# Google Places API Key - Get from https://console.cloud.google.com/ (temporarily disabled)
# GOOGLE_PLACES_API_KEY=your_google_places_api_key_here

# Google Gemini API Key - Get from https://makersuite.google.com/app/apikey
GEMINI_API_KEY=your_gemini_api_key_here

# Anthropic Claude API Key - Get from https://console.anthropic.com/
CLAUDE_API_KEY=your_claude_api_key_here

# Logging level (optional)
LOG_LEVEL=INFO
```

### 3. API Keys Setup

#### Google Gemini API
1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Create a new API key
3. Add it to your `.env` file as `GEMINI_API_KEY`

#### Google Places API *(temporarily disabled)*
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Enable the Places API
3. Create credentials (API Key)
4. Add it to your `.env` file as `GOOGLE_PLACES_API_KEY`

#### QLoo API
1. Sign up at [QLoo](https://qloo.com/)
2. Get your API key
3. Add it to your `.env` file as `QLOO_API_KEY`

#### Anthropic Claude API
1. Go to [Anthropic Console](https://console.anthropic.com/)
2. Create an API key
3. Add it to your `.env` file as `CLAUDE_API_KEY`

### 4. Run the Application

```bash
uvicorn app:app --reload
```

The API will be available at `http://localhost:8000`

## API Endpoints

### POST /generate-plan

Generate a personalized travel plan based on user preferences.

**Request Body:**
```json
{
  "destination": "Tokyo, Japan",
  "travel_dates": {
    "start": "2024-11-15",
    "end": "2024-11-22"
  },
  "budget": "high",
  "interests": ["technology", "sushi", "gardens"],
  "group_type": "friends",
  "serendipity_engine": true,
  "special_needs": ["LGBTQ"],
  "pace": "intensive"
}
```

### POST /submit-feedback

Submit feedback for generated travel plans.

## Architecture

- **Agents**: AI-powered modules for different aspects of travel planning
- **Services**: External API integrations (QLoo, Google Places *disabled*)
- **Schemas**: Pydantic models for data validation
- **Prompts**: Jinja2 templates for AI prompts

## Error Resolution

If you encounter authentication errors:
1. Ensure all API keys are properly set in your `.env` file
2. Verify API keys are valid and have proper permissions
3. Check that required APIs are enabled in your Google Cloud Console

## Notes

- **Google Places API**: Currently disabled to reduce API dependencies. Review functionality will show placeholder text.
- **Review Summaries**: Will display "Reviews temporarily disabled" instead of actual reviews.
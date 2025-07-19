# Google Places API functionality temporarily disabled
# from typing import List, Dict, Any
# import requests
# from utils.config import settings
# import logging

# logger = logging.getLogger(__name__)

# def fetch_place_reviews(place_name: str, location: str, max_reviews: int = 5) -> List[Dict[str, Any]]:
#     """Fetches reviews for a place using Google Places API"""
#     api_key = settings.GOOGLE_PLACES_API_KEY
#     base_url = "https://maps.googleapis.com/maps/api/place/findplacefromtext/json"
    
#     try:
#         # First, find the place
#         params = {
#             "input": f"{place_name}, {location}",
#             "inputtype": "textquery",
#             "fields": "place_id",
#             "key": api_key
#         }
        
#         response = requests.get(base_url, params=params)
#         data = response.json()
        
#         if data.get('status') != 'OK' or not data.get('candidates'):
#             logger.warning(f"Place not found: {place_name}")
#             return []
        
#         place_id = data['candidates'][0]['place_id']
        
#         # Then, get place details with reviews
#         details_url = "https://maps.googleapis.com/maps/api/place/details/json"
#         details_params = {
#             "place_id": place_id,
#             "fields": "reviews",
#             "key": api_key
#         }
        
#         details_response = requests.get(details_url, params=details_params)
#         details_data = details_response.json()
        
#         if details_data.get('status') != 'OK':
#             logger.warning(f"Could not fetch details for: {place_name}")
#             return []
        
#         reviews = details_data.get('result', {}).get('reviews', [])
#         return reviews[:max_reviews]
        
#     except Exception as e:
#         logger.error(f"Google Places API error: {str(e)}")
#         return []

from typing import List, Dict, Any

def fetch_place_reviews(place_name: str, location: str, max_reviews: int = 5) -> List[Dict[str, Any]]:
    """Placeholder function - Google Places API disabled"""
    return []
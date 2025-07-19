import requests
from pydantic import BaseModel
from utils.config import settings
from typing import Any, Dict
import logging

logger = logging.getLogger(__name__)

class QlooAPI:
    BASE_URL = "https://hackathon.api.qloo.com/"
    
    def __init__(self):
        self.api_key = settings.QLOO_API_KEY
        self.session = requests.Session()
        self.session.headers.update({"X-API-KEY": self.api_key})
        
    def fetch_cultural_data(self, params: Dict[str, Any]) -> Dict:
        """Fetches cultural affinity data from QLoo API"""
        try:
            response = self.session.get(
                f"{self.BASE_URL}/cultural_affinities",
                params=params,
                timeout=10
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            logger.error(f"QLoo API request failed: {str(e)}")
            raise RuntimeError("Cultural data fetch failed")

# Singleton instance
qloo_api = QlooAPI()

def fetch_qloo_data(query_params: dict) -> dict:
    """Public interface for fetching QLoo data"""
    return qloo_api.fetch_cultural_data(query_params)
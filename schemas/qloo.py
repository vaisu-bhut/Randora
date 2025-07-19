from pydantic import BaseModel
from typing import List, Optional

class QlooQueryParams(BaseModel):
    location: str
    category: Optional[str] = None
    affinity_categories: Optional[List[str]] = None
    affinity_strength: float = 0.8
    novelty_boost: bool = False
    limit: int = 20

class QlooVenue(BaseModel):
    id: str
    name: str
    category: str
    affinity_score: float
    description: str
    address: str
    coordinates: dict

class QlooResponse(BaseModel):
    venues: List[QlooVenue]
    metadata: dict
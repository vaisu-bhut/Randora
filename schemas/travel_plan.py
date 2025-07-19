import uuid
from pydantic import BaseModel, Field
from typing import List, Dict, Optional, Any
from datetime import time

class Activity(BaseModel):
    name: str
    type: str = Field(..., description="Activity category")
    description: str
    start_time: time
    end_time: time
    location: str
    cultural_affinity_score: float = Field(..., ge=0, le=1)

class DayPlan(BaseModel):
    date: str
    summary: str
    activities: List[Activity]

class TravelPlan(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    theme: str
    suitability: str
    days: List[DayPlan]

class TravelPlanOutput(BaseModel):
    plans: List[TravelPlan]
    feedback_token: str
    qloo_metadata: Dict[str, Any]
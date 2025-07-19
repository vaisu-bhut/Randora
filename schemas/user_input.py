from pydantic import BaseModel, Field
from typing import List, Literal, Optional

class UserInput(BaseModel):
    destination: str = Field(..., min_length=3, example="Paris, France")
    travel_dates: dict = Field(..., example={"start": "2024-09-01", "end": "2024-09-07"})
    budget: Literal["low", "medium", "high", "luxury"] = "medium"
    interests: List[str] = Field(..., min_items=1, example=["art", "fine dining"])
    group_type: Literal["solo", "couple", "family", "friends"] = "couple"
    serendipity_engine: bool = False
    special_needs: Optional[List[Literal["LGBTQ", "neurodivergent"]]] = None
    pace: Literal["relaxed", "moderate", "intensive"] = "moderate"
    
    model_config = {
        "json_schema_extra": {
            "example": {
                "destination": "Tokyo, Japan",
                "travel_dates": {"start": "2024-11-15", "end": "2024-11-22"},
                "budget": "high",
                "interests": ["technology", "sushi", "gardens"],
                "group_type": "friends",
                "serendipity_engine": True,
                "special_needs": ["LGBTQ"],
                "pace": "intensive"
            }
        }
    }
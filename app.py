from fastapi import FastAPI, HTTPException
from agents.query_generator import generate_qloo_query
from agents.data_transformer import transform_to_travel_plans
from agents.inclusivity_checker import check_inclusivity
from agents.review_attacher import attach_reviews
from services.qloo_api import fetch_qloo_data
from schemas.user_input import UserInput
from schemas.travel_plan import TravelPlanOutput
from utils.logger import logger
from fastapi import Body
from datetime import datetime
import os

app = FastAPI(
    title="Voyant Travel Planner",
    description="AI-powered travel planning with cultural intelligence",
    version="1.0"
)

@app.post("/generate-plan", response_model=TravelPlanOutput)
async def generate_travel_plan(user_input: UserInput):
    """Orchestrates the agent workflow from user input to final travel plan"""
    try:
        # Agent 1: Generate QLoo query
        qloo_query = generate_qloo_query(user_input)

        print(qloo_query)
        
        # Fetch data from QLoo API
        qloo_data = fetch_qloo_data(qloo_query)
        
        # Agent 2: Transform to travel plans
        travel_plans = transform_to_travel_plans(qloo_data)
        
        # Agent 3: Inclusivity check (conditional)
        if user_input.special_needs:
            travel_plans = check_inclusivity(travel_plans, user_input.special_needs)
        
        # Agent 4: Attach reviews
        final_plans = attach_reviews(travel_plans)
        
        # Prepare feedback mechanism
        feedback_token = os.urandom(16).hex()
        
        return {
            "plans": final_plans,
            "feedback_token": feedback_token,
            "qloo_metadata": qloo_data.get("metadata", {})
        }
        
    except Exception as e:
        logger.error(f"Plan generation failed: {str(e)}")
        raise HTTPException(status_code=500, detail="Travel plan generation failed")
    

# Add after the main endpoint
feedback_db = {}  # In production, use a database

@app.post("/submit-feedback")
async def submit_feedback(feedback_token: str = Body(...), 
                         comments: str = Body(...), 
                         rating: int = Body(..., ge=1, le=5)):
    """Stores user feedback for improvement"""
    feedback_db[feedback_token] = {
        "comments": comments,
        "rating": rating,
        "timestamp": datetime.utcnow()
    }
    return {"status": "feedback received"}
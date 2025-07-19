from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from schemas.travel_plan import TravelPlan, Activity
from utils.config import settings
from typing import List
import logging
import json

logger = logging.getLogger(__name__)

def check_inclusivity(travel_plans: List[TravelPlan], special_needs: List[str]) -> List[TravelPlan]:
    """Checks and modifies travel plans for inclusivity based on special needs"""
    if not special_needs:
        return travel_plans

    # Debug: Check if API key is loaded
    if not settings.GEMINI_API_KEY:
        logger.error("GEMINI_API_KEY not found in environment variables")
        raise RuntimeError("GEMINI_API_KEY is required but not set")
    
    logger.info(f"Using Gemini API key for inclusivity check: {settings.GEMINI_API_KEY[:10]}...")

    llm = ChatGoogleGenerativeAI(
        model="gemini-1.5-pro-latest", 
        temperature=0.2,
        google_api_key=settings.GEMINI_API_KEY
    )
    parser = JsonOutputParser(pydantic_object=TravelPlan)

    # Load prompt template
    with open("prompts/inclusivity.jinja2") as f:
        prompt_template = f.read()
    
    prompt = ChatPromptTemplate.from_template(prompt_template)
    
    chain = prompt | llm | parser

    modified_plans = []
    for plan in travel_plans:
        try:
            # Convert plan to JSON string for processing
            plan_json = plan.model_dump_json()
            
            # Process each day's activities for inclusivity
            result = chain.invoke({
                "travel_plan": plan_json,
                "special_needs": ", ".join(special_needs),
                "destination": plan.days[0].activities[0].location if plan.days else "Unknown"
            })
            
            modified_plans.append(TravelPlan(**result))
        except Exception as e:
            logger.error(f"Inclusivity check failed for plan {plan.id}: {str(e)}")
            # Fallback to original plan if modification fails
            modified_plans.append(plan)

    return modified_plans
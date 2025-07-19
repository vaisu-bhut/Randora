from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from schemas.travel_plan import TravelPlan
import logging
import json

logger = logging.getLogger(__name__)

def transform_to_travel_plans(qloo_data: dict) -> list:
    """Transforms raw QLoo data into structured travel plans using Claude"""
    llm = ChatAnthropic(model="claude-3-opus-20240229", temperature=0.4)
    parser = JsonOutputParser(pydantic_object=TravelPlan)
    
    prompt = ChatPromptTemplate.from_template(
        "Transform this cultural affinity data into 3 comprehensive travel plans:\n"
        "QLoo Data: {qloo_data}\n\n"
        "Requirements:\n"
        "- Create diverse daily itineraries\n"
        "- Include time slots from 8AM to 10PM\n"
        "- Balance activity types (cultural, dining, leisure)\n"
        "- Respect these constraints: {constraints}\n\n"
        "Output format: {format_instructions}"
    )
    
    chain = prompt | llm | parser
    
    try:
        constraints = {
            "max_activities_per_day": 5,
            "dining_interval": "2-3 hours"
        }
        
        return chain.invoke({
            "qloo_data": json.dumps(qloo_data, indent=2),
            "constraints": json.dumps(constraints),
            "format_instructions": parser.get_format_instructions()
        })
    except Exception as e:
        logger.error(f"Data transformation failed: {str(e)}")
        raise RuntimeError("Travel plan creation failed")
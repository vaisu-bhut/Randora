from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate
# from services.google_places import fetch_place_reviews
from schemas.travel_plan import Activity, TravelPlan
from typing import List
import logging
import json

logger = logging.getLogger(__name__)

def attach_reviews(travel_plans: List[TravelPlan]) -> List[TravelPlan]:
    """Attaches summarized reviews to each activity in the travel plans"""
    # Review attachment functionality temporarily disabled
    # llm = ChatAnthropic(model="claude-3-sonnet-20240229", temperature=0.3)

    # Load prompt template
    # with open("prompts/review_summary.jinja2") as f:
    #     prompt_template = f.read()
    
    # prompt = ChatPromptTemplate.from_template(prompt_template)
    # chain = prompt | llm

    for plan in travel_plans:
        for day in plan.days:
            for activity in day.activities:
                # Reviews functionality disabled
                # reviews = fetch_place_reviews(activity.name, activity.location)
                # if reviews:
                #     try:
                #         # Summarize reviews
                #         summary = chain.invoke({
                #             "reviews": json.dumps(reviews),
                #             "place_name": activity.name
                #         }).content
                        
                #         # Attach summary to activity
                #         activity.review_summary = summary
                #     except Exception as e:
                #         logger.error(f"Review summarization failed for {activity.name}: {str(e)}")
                #         activity.review_summary = "Reviews not available"
                # else:
                #     activity.review_summary = "No reviews found"
                
                # Set placeholder review summary
                activity.review_summary = "Reviews temporarily disabled"

    return travel_plans
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from schemas.qloo import QlooQueryParams
from schemas.user_input import UserInput
from utils.config import settings
import logging

logger = logging.getLogger(__name__)

def generate_qloo_query(user_input: UserInput) -> dict:
    """Generates optimized QLoo API query parameters using Gemini"""
    # Debug: Check if API key is loaded
    if not settings.GEMINI_API_KEY:
        logger.error("GEMINI_API_KEY not found in environment variables")
        raise RuntimeError("GEMINI_API_KEY is required but not set")
        
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.0-flash",
        temperature=0.7 if user_input.serendipity_engine else 0.3,
        google_api_key=settings.GEMINI_API_KEY
    )
    
    parser = JsonOutputParser(pydantic_object=QlooQueryParams)
    
    prompt = ChatPromptTemplate.from_template(
        "You're a travel API specialist. Convert these user preferences into optimized QLoo API parameters:\n"
        "User needs: {user_input}\n\n"
        "Key considerations:\n"
        "- Serendipity mode: {serendipity}\n"
        "- Budget level: {budget}\n"
        "- Group type: {group_type}\n\n"
        "Output JSON matching this schema:\n{schema}"
    )
    
    chain = prompt | llm | parser
    
    try:
        return chain.invoke({
            "user_input": user_input,
            "serendipity": "ON" if user_input.serendipity_engine else "OFF",
            "budget": user_input.budget,
            "group_type": user_input.group_type,
            "schema": QlooQueryParams.schema_json(indent=2)
        })
    except Exception as e:
        logger.error(f"Query generation failed: {str(e)}")
        raise RuntimeError("Failed to generate QLoo query parameters")
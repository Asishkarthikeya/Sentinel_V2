import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

def get_llm():
    """
    Returns the configured LLM for the agents.
    Using Gemini for Sentinel V2.
    """
    api_key = os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        print("WARNING: GOOGLE_API_KEY not found in environment. Agents will fail.")
        
    return ChatGoogleGenerativeAI(
        model="gemini-1.5-pro", # Standard model for complex reasoning
        temperature=0.2, # Low temperature for more deterministic/factual finance answers
        google_api_key=api_key,
        convert_system_message_to_human=True
    )

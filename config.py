import os
from dotenv import load_dotenv

def setup_environment():
    load_dotenv()
    
    openai_key = os.getenv("OPENAI_API_KEY")
    if not openai_key:
        raise ValueError("CRITICAL ERROR: OPENAI_API_KEY not found in .env file")
    
    os.environ["LANGCHAIN_TRACING_V2"] = "true"
    os.environ["LANGCHAIN_PROJECT"] = "Self-Healing-Code-Engineer"

setup_environment()
import os

from dotenv import load_dotenv

from langchain_community.llms import Ollama

# Load environment variables
load_dotenv()

# Read model name from .env
MODEL_NAME = os.getenv("OLLAMA_MODEL")

# Read Ollama URL
OLLAMA_URL = os.getenv("OLLAMA_BASE_URL")

# Initialize LLM
llm = Ollama(

    model=MODEL_NAME,

    base_url=OLLAMA_URL
)
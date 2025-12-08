import os
from dotenv import load_dotenv

# Load .env file into environment variables
load_dotenv()

# LLM CREDENTIALS
AWARI_API_KEY = os.getenv("awarri_write_key")
# AWARI_API_URL = os.getenv("AWARI_API_URL", "https://api.awari.com/v1/chat")
MODEL_NAME = os.getenv("MODEL_NAME", "awari-llm-v2")
TEMPERATURE = float(os.getenv("TEMPERATURE", 0.6))
MAX_TOKENS = int(os.getenv("MAX_TOKENS", 500))

# APP SETTINGS
DEBUG = os.getenv("DEBUG", "false").lower() == "true"

# BUSINESS LOGIC CONFIG 
SPENDING_SPIKE_MULTIPLIER = float(os.getenv("SPENDING_SPIKE_MULTIPLIER", 1.3))
BUDGET_WARNING_LEVEL = float(os.getenv("BUDGET_WARNING_LEVEL", 0.8))

# ECURITY / CORS 
ALLOWED_ORIGINS = [
    "https://kudipal.netlify.app", 
    "http://localhost:3000"
]

import os
import requests
from dotenv import load_dotenv

load_dotenv()  # Load `.env` variables

AWARI_API_KEY = os.getenv("AWARI_API_KEY")
AWARI_BASE_URL = "https://api.awari.ai/v1/chat/completions"   # Replace with correct endpoint when docs updated


class AwariClient:
    def __init__(self):
        if not AWARI_API_KEY:
            raise ValueError("AWARI_API_KEY is missing in the .env file!")
        
        self.api_key = AWARI_API_KEY
        self.url = AWARI_BASE_URL

    def generate_response(self, prompt: str, system_prompt: str = None):
        """
        Sends a prompt to AWARI LLM and returns the generated text.
        """

        payload = {
            "model": "N-ATLaS",  
            "messages": [
                {"role": "system", "content": system_prompt or "You are KudiPAL, an AI financial assistant."},
                {"role": "user", "content": prompt}
            ]
        }

        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.api_key}"
        }

        try:
            response = requests.post(self.url, json=payload, headers=headers)
            response.raise_for_status()
            data = response.json()

            return data["choices"]
        

        you have remove the market_brief_engine.py, alerts_engine.py, priority_engine.py, prompt_template.py, summary_engine.py from the services folder

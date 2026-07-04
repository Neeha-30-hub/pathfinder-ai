"""
core/base_agent.py
===================
BaseAgent - Parent class for all 7 PATHFINDER agents.

Every agent:
  - Has a name and description
  - Calls Gemini API with a structured prompt
  - Returns structured text output
  - Handles API errors gracefully
  - Never logs personal data
"""

import os
import sys
import google.generativeai as genai
from dotenv import load_dotenv
from core.simulator import get_simulated_response

load_dotenv()

# Configure Gemini - key comes from .env file, NEVER hardcoded
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Global flag to print simulation warning only once
_simulation_warning_shown = False


def _check_key_valid(key: str) -> bool:
    if not key:
        return False
    # Check for placeholder values
    if "your_gemini_api_key" in key or "pathfinder-ai" in key or "AIzaSy" not in key:
        return False
    return True


if _check_key_valid(GEMINI_API_KEY):
    try:
        genai.configure(api_key=GEMINI_API_KEY)
    except Exception:
        pass


class BaseAgent:
    """
    Base class for all PATHFINDER agents.
    Subclasses must implement: agent_name, description, build_prompt()
    """

    agent_name: str = "BaseAgent"
    description: str = "Base agent"

    def __init__(self):
        self.model = None
        if _check_key_valid(GEMINI_API_KEY):
            try:
                # Use Gemini 1.5 Flash - fast and free tier friendly
                self.model = genai.GenerativeModel(
                    model_name="gemini-1.5-flash",
                    generation_config={
                        "temperature": 0.7,
                        "max_output_tokens": 2048,
                        "top_p": 0.9,
                    }
                )
            except Exception:
                self.model = None

    def build_prompt(self, context: dict) -> str:
        raise NotImplementedError(f"{self.agent_name} must implement build_prompt()")

    async def run(self, context: dict) -> str:
        """
        Run this agent: build prompt → call Gemini → return result.
        Falls back to a high-quality local simulation if the API key is not configured or the call fails.
        """
        global _simulation_warning_shown
        
        prompt = self.build_prompt(context)
        
        if self.model is not None:
            try:
                response = self.model.generate_content(prompt)
                return response.text
            except Exception:
                # If API call fails, fall back to simulation
                pass
                
        # Show warning once
        if not _simulation_warning_shown:
            print("\n⚠️  [WARNING] GEMINI_API_KEY is not configured or invalid.")
            print("   PATHFINDER AI is running in SIMULATION/DEMO MODE with offline AI models.\n")
            _simulation_warning_shown = True
            
        return get_simulated_response(self.agent_name, context)


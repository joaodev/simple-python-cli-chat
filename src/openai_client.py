import os
import logging
from dotenv import load_dotenv
import openai

logger = logging.getLogger(__name__)


class OpenAIClient:
    
    def __init__(self):
        load_dotenv()
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key or not api_key.strip():
            raise ValueError("OPENAI_API_KEY is not set. Please configure it in your .env file.")
        self.client = openai.OpenAI(api_key=api_key)

    def create_completion(self, messages):
        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=messages,
                tools=[
                    {
                        "type": "function",
                        "function": {
                            "name": "end_conversation",
                            "description": "End the conversation when the user asks to stop chatting.",
                            "parameters": {
                                "type": "object",
                                "properties": {},
                                "required": []
                            }
                        }
                    }
                ],
                tool_choice="auto"
            )
            return response
        except (openai.APIConnectionError, openai.RateLimitError, openai.APIStatusError, openai.APIError) as error:
            logger.error("OpenAI API request failed: %s", error)
            return None
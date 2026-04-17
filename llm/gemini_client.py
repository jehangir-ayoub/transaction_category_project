import google.generativeai as genai
from django.conf import settings
from .base import BaseLLM

genai.configure(api_key=settings.GEMINI_API_KEY)

class GeminiClient(BaseLLM):

    def generate(self, prompt: str) -> dict:
        try:
            model = genai.GenerativeModel("gemini-3-flash-preview")
            response = model.generate_content(prompt)

            return {
                "choices": [
                    {
                        "message": {
                            "content": response.text
                        }
                    }
                ]
            }

        except Exception as e:
            raise Exception(f"Gemini failed: {str(e)}")
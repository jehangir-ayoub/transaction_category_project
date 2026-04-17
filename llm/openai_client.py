from openai import OpenAI
from django.conf import settings
from .base import BaseLLM

client = OpenAI(api_key=settings.OPENAI_API_KEY)

class OpenAIClient(BaseLLM):

    def generate(self, prompt: str) -> dict:
        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                temperature=0
            )

            return {
                "choices": [
                    {
                        "message": {
                            "content": response.choices[0].message.content
                        }
                    }
                ]
            }

        except Exception as e:
            raise Exception(f"OpenAI failed: {str(e)}")
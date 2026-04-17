from .context_builder import ContextBuilder
from .response_formatter import ResponseFormatter

from llm.gemini_client import GeminiClient
from llm.openai_client import OpenAIClient


class CategorizationService:

    def __init__(self):
        self.gemini = GeminiClient()
        self.openai = OpenAIClient()

    def categorize(self, data):
        prompt = ContextBuilder().build(data)

        # 🔥 TRY GEMINI FIRST
        try:
            raw = self.gemini.generate(prompt)
            return ResponseFormatter().format(raw)

        except Exception as gemini_error:
            print("Gemini failed:", gemini_error)

        # 🔥 FALLBACK TO OPENAI
        try:
            raw = self.openai.generate(prompt)
            return ResponseFormatter().format(raw)

        except Exception as openai_error:
            print("OpenAI failed:", openai_error)

        # 🔥 FINAL FAILURE
        return {
            "category": "Unknown",
            "confidence": 0.0,
            "reasoning": "Both Gemini and OpenAI failed"
        }
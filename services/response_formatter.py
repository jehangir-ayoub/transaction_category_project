import json

class ResponseFormatter:

    def format(self, raw):
        try:
            content = raw['choices'][0]['message']['content']
            parsed = json.loads(content)

            # 🔥 normalize confidence
            confidence = parsed.get("confidence", 0.5)

            if confidence >= 0.95:
                confidence = 0.9
            elif confidence <= 0:
                confidence = 0.5

            parsed["confidence"] = round(confidence, 2)

            return parsed

        except Exception:
            return {
                "category": "Unknown",
                "confidence": 0.0,
                "reasoning": "Failed to parse LLM response"
            }
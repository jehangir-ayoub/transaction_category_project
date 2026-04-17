from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from llm.openai_client import OpenAIClient
from services.categorization_service import CategorizationService
from schemas.schema import TransactionInput

from services.categorization_service import CategorizationService

class CategorizeView(APIView):

    def post(self, request):
        try:
            validated = TransactionInput(**request.data)

            service = CategorizationService()  # ✅ no LLM passed now
            result = service.categorize(validated.dict())

            return Response(result)

        except Exception as e:
            return Response({"error": str(e)}, status=400)

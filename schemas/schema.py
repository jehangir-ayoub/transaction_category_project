from pydantic import BaseModel, Field
from typing import List, Optional

class TransactionInput(BaseModel):
    description: str
    vendor: Optional[str]
    industry: str
    categories: List[str]
    history: List[dict]

class CategorizationOutput(BaseModel):
    category: str
    confidence: float = Field(ge=0, le=1)
    reasoning: str


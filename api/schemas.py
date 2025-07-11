from pydantic import BaseModel
from typing import List, Optional

class ProductData(BaseModel):
    product_id: str
    cost: float
    current_price: float
    inventory: int
    demand: float
    competitor_prices: List[float]
    market_trend: float

class PriceRecommendation(BaseModel):
    product_id: str
    recommended_price: float
    explanation: Optional[str] = None

class AgentRequest(BaseModel):
    question: str

class AgentResponse(BaseModel):
    answer: str

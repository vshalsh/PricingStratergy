from fastapi import FastAPI
from .schemas import ProductData, PriceRecommendation, AgentRequest, AgentResponse
from .model import recommend_price
from .dummy_data import generate_dummy_products
from .llm_agent import ask_llm

app = FastAPI(title="Pricing Optimization AI API")

@app.get("/generate-data", response_model=list[ProductData])
def generate_data():
    return generate_dummy_products()

@app.post("/recommend-price", response_model=PriceRecommendation)
def recommend(product: ProductData):
    price = recommend_price(product)
    explanation = (
        f"Price uses cost, demand, competitor avg ({round(sum(product.competitor_prices)/len(product.competitor_prices),2)}), "
        f"market trend ({product.market_trend}), and inventory ({product.inventory})."
    )
    return PriceRecommendation(
        product_id=product.product_id,
        recommended_price=price,
        explanation=explanation
    )

@app.post("/ask-agent", response_model=AgentResponse)
def agent(req: AgentRequest):
    answer = ask_llm(req.question)
    return AgentResponse(answer=answer)

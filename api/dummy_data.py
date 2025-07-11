import random
from .schemas import ProductData

def generate_dummy_products(n=8):
    products = []
    for i in range(n):
        cost = random.uniform(10, 100)
        current_price = cost * random.uniform(1.1, 1.5)
        inventory = random.randint(10, 200)
        demand = random.uniform(0, 1)
        competitor_prices = [
            current_price * random.uniform(0.9, 1.1) for _ in range(random.randint(2, 5))
        ]
        market_trend = random.uniform(-1, 1)
        products.append(
            ProductData(
                product_id=f"PROD_{i+1}",
                cost=round(cost, 2),
                current_price=round(current_price, 2),
                inventory=inventory,
                demand=round(demand, 2),
                competitor_prices=[round(cp, 2) for cp in competitor_prices],
                market_trend=round(market_trend, 2)
            )
        )
    return products

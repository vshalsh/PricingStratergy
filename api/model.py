import numpy as np
from .schemas import ProductData

def recommend_price(product: ProductData) -> float:
    w_cost, w_demand, w_competitor, w_market = 0.3, 0.2, 0.3, 0.2
    avg_competitor = np.mean(product.competitor_prices) if product.competitor_prices else product.current_price
    price = (
        w_cost * product.cost * 1.15 +
        w_demand * (product.demand * product.current_price * 0.02) +
        w_competitor * avg_competitor +
        w_market * (product.current_price * (1 + product.market_trend * 0.05))
    )
    if product.inventory > 100 and product.demand < 0.5:
        price *= 0.97
    return max(round(price, 2), product.cost + 0.01)

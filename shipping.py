def shipping_cost(order_total: int) -> int:
    """Return the shipping cost for an order in whole dollars."""
    return 0 if order_total >= 50 else 5

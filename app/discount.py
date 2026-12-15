import os

def final_price(amount: int) -> int:
    if amount <= 0:
        raise ValueError("amount must be positive")
    if amount >= 5000:
        return int(amount * 0.95)
    return amount

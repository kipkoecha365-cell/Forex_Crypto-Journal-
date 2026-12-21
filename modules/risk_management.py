from decimal import Decimal

def calculate_risk_amount(account_balance, risk_percentage):
    balance = Decimal(str(account_balance))
    percentage = Decimal(str(risk_percentage))

    if not balance.is_finite() or not percentage.is_finite():
        raise ValueError("Values must be finite.")

    if balance <= 0:
        raise ValueError("Balance must be positive.")

    if percentage <= 0 or percentage > 100:

        raise ValueError("Risk percentage must be above 0 and at most 100.")

    return balance * percentage / Decimal("100")

def calculate_reward_risk_ratio(risk_amount, planned_reward):
    risk = Decimal(str(risk_amount))
    reward = Decimal(str(planned_reward))

    if not risk.is_finite() or not reward.is_finite():
        raise ValueError("Values must be finite.")
    if risk <= 0:
        raise ValueError("Risk must be positive")
    if reward < 0:
        raise ValueError("Reward cannot be negative")
    return reward / risk
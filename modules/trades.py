
from datetime import datetime
from decimal import Decimal

from database.connection import get_connection


from utils.validators import (
    validate_positive_decimal,
    validate_choice
)

def add_trade(
    account_id,
    asset_id,
    direction,
    entry_price,
    quantity,
    entry_time,
    account_currency,
    stop_loss=None,
    take_profit=None,
    strategy_id=None,
    session_id=None,
    notes=""
):
    direction = validate_choice(direction, ["BUY", "SELL"])
    entry_price = validate_positive_decimal(entry_price)
    quantity = validate_positive_decimal(quantity)

    if not isinstance(entry_time, datetime):
        raise ValueError("entry_time must be a datetime object.")

    if stop_loss is not None:
        stop_loss = validate_positive_decimal(stop_loss)

    if take_profit is not None:
        take_profit = validate_positive_decimal(take_profit)

    account_currency = str(account_currency).strip().upper()

    if len(account_currency) != 3:
        raise ValueError("Account currency must be three letters.")

    if direction == "BUY":
        if stop_loss is not None and stop_loss >= entry_price:
            raise ValueError("BUY stop-loss must be below entry price.")

        if take_profit is not None and take_profit <= entry_price:

            raise ValueError("BUY take-profit must be above entry price.")
    if direction == "SELL":
        if stop_loss is not None and stop_loss <= entry_price:
            raise ValueError("SELL stop-loss must be above entry price.")

        if take_profit is not None and take_profit >= entry_price:
            raise ValueError("SELL take-profit must be below entry price.")

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO trades (
                account_id,
                asset_id,
                strategy_id,
                session_id,
                direction,
                entry_price,
                quantity,
                stop_loss,
                take_profit,
                entry_time,
                account_currency,
                notes
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """,
            (
                account_id,
                asset_id,
                strategy_id,
                session_id,
                direction,
                entry_price,
                quantity,
                stop_loss,
                take_profit,
                entry_time,
                account_currency,
                notes

            )
        )

        connection.commit()
        return cursor.lastrowid

    except Exception:
        connection.rollback()
        raise
    finally:
        cursor.close()
        connection.close()


def get_trades():

    connection = get_connection()

    try:

        cursor = connection.cursor(dictionary=True)

        cursor.execute(
        """
        SELECT
            t.*,
            a.account_name,
            s.symbol,
            s.market_type


        FROM trades t
        JOIN accounts a ON t.account_id = a.account_id
        JOIN assets s ON t.asset_id = s.asset_id
        ORDER BY t.entry_time DESC
        """
        )

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()

def get_open_trades():
    connection = get_connection()

    try:
        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            """
            SELECT *
            FROM trades
            WHERE status = 'open'
            ORDER BY entry_time DESC
            """
        )

        return cursor.fetchall()

    finally:

        cursor.close()
        connection.close()



def calculate_linear_trade_pnl(
        direction,
        entry_price,
        exit_price,
        quantity,
        multiplier,
        quote_to_account_rate,
        fees=0,
        swap_funding=0
        
):
    from decimal import Decimal
    direction = str(direction).upper()


    if direction not in ("BUY", "SELL"):
        raise ValueError("Direction must be BUY or SELL.")

    entry_price = Decimal(str(entry_price))

    exit_price = Decimal(str(exit_price))
    quantity = Decimal(str(quantity))
    multiplier = Decimal(str(multiplier))
    conversion = Decimal(str(quote_to_account_rate))
    fees = Decimal(str(fees))
    swap_funding = Decimal(str(swap_funding))

    values = [
        entry_price,
        exit_price,
        quantity,
        multiplier,
        conversion,
        fees,
        swap_funding
    ]

    if not all(value.is_finite() for value in values):
        raise ValueError("All financial values must be finite.")

    if min(entry_price, exit_price, quantity, multiplier, conversion) <= 0:
        raise ValueError("Prices, quantity, multiplier and conversion must be positive.")

    if fees <= 0:
        raise ValueError("Fees cannot be negative")

    if fees < 0:
        raise ValueError("Fees cannot be negative.")

    if direction == "BUY":
        price_difference = exit_price - entry_price

    else:
        price_difference = entry_price - exit_price

    gross_quote_pnl = price_difference * quantity * multiplier
    gross_account_pnl = gross_quote_pnl * conversion
    net_account_pnl = gross_account_pnl - fees + swap_funding


    return {
        "gross_pnl": gross_account_pnl,
        "fees": fees,
        "swap_funding": swap_funding,
        "net_pnl": net_account_pnl
    }

def close_trade(
    trade_id,
    exit_price,
    exit_time,
    gross_pnl,
    fees,
    swap_funding=0
):
    from decimal import Decimal

    exit_price = Decimal(str(exit_price))

    gross_pnl = Decimal(str(gross_pnl))
    fees = Decimal(str(fees))
    swap_funding = Decimal(str(swap_funding))

    if not all(
        value.is_finite()
        for value in (exit_price, gross_pnl, fees, swap_funding)
    ):
        raise ValueError("Financial values must be finite.")

    if exit_price <= 0:
        raise ValueError("Financial values must be positive.")

    if fees < 0:

        raise ValueError("Fees cannot be negative.")

    if not isinstance(exit_time, datetime):
        raise ValueError("exit_time must be a datetime object")

    connection = get_connection()

    try:

        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT entry_time, status
            FROM trades
            WHERE trade_id = %s
            FOR UPDATE
            """,
            (trade_id,)
        )

        trade = cursor.fetchone()

        if trade is None:
            raise ValueError("Trade not found.")

        if trade[1] != "OPEN":
            raise ValueError("Only open trades can be closed")

        if exit_time < trade[0]:
            raise ValueError("Exit time cannot be before entry time.")

        net_pnl = gross_pnl - fees + swap_funding

        cursor.execute(
            """
            UPDATE trades
            SET
                exit_price = %s,
                exit_time = %s,
                gross_pnl = %s,
                fees = %s,
                swap_funding = %s,
                net_pnl = %s,
                status = 'CLOSED'
            WHERE trade_id = %s

            """,
            (
                exit_price,
                exit_time,
                gross_pnl,
                fees,
                swap_funding,
                net_pnl,
                trade_id

            )
        )

        connection.commit()
        return net_pnl
    except Exception:

        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


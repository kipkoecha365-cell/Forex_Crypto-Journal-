

from database.connection import get_connection

from utils.validators import validate_non_empty_text

def add_asset(symbol, asset_name, market_type, base_currency, quote_currency):
    symbol = validate_non_empty_text(symbol).upper()
    asset_name = validate_non_empty_text(asset_name)
    market_type = validate_non_empty_text(market_type).upper()
    base_currency = validate_non_empty_text(base_currency).upper()
    quote_currency = validate_non_empty_text(quote_currency).upper()

    if market_type not in ("FOREX", "CRYPTO"):
        raise ValueError("Market type must be FOREX or CRYPTO.")

    connection = get_connection()

    try:

        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO assets
            (symbol, asset_name, market_type, base_currency, quote_currency)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (
                symbol,
                asset_name,
                market_type,
                base_currency,
                quote_currency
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

def get_assets():
    connection = get_connection()

    try:
        cursor = connection.cursor(dictionary=True)

        cursor.execute("SELECT * FROM assets ORDER BY symbol")

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()
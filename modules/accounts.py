from database.connection import get_connection


from utils.validators import (
    validate_non_empty_text,
    validate_positive_decimal
)

def add_account(name, broker, account_type, balance, currency):

    name = validate_non_empty_text(name)
    account_type = account_type.upper()
    balance = validate_positive_decimal(balance)
    currency = validate_non_empty_text(currency).upper()


    if account_type not in ("DEMO", "LIVE"):
        raise ValueError("Account type must be DEMO or LIVE.")

    if len(currency) != 3:
        raise ValueError("Currency must be a three-letter code.")

    connection = get_connection()

    try:

        cursor = connection.cursor()

        query = """
            INSERT INTO accounts
            (account_name, broker, account_type, initial_balance, currency)
            VALUES (%s, %s, %s, %s, %s)
        """

        cursor.execute(
            query,
            (name, broker, account_type, balance, currency)
        )

        connection.commit()

        return cursor.lastrowid

    except Exception:
        connection.rollback()

        raise

    finally:

        cursor.close()
        connection.close()

def get_accounts():
    connection = get_connection()

    try:

        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            """
            SELECT *
            FROM accounts
            ORDER BY account_id DESC 
            """
        )


        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()
        

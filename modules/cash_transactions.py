from database.connection import get_connection
from utils.validators import validate_positive_decimal, validate_choice



def add_cash_transaction(
    account_id,
    transaction_type,
    amount,
    transaction_date,
    description=""
):
    transaction_type = validate_choice(
        transaction_type,
        ["DEPOSIT", "WITHDRAWAL"]
    )

    amount = validate_positive_decimal(amount)

    connection = get_connection()


    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO cash_transactions(
                account_id,
                transaction_type,
                amount,
                transaction_date,
                description
            )
            VALUES (%s, %s, %s, %s, %s)
            """,
            (
                account_id,
                transaction_type,
                amount,
                transaction_date,
                description
            )
    
        )
        connection.commit()

        return cursor.lastrowid

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()

def get_cash_transactions(account_id):

    connection = get_connection()

    try:
        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            """
            SELECT *
            FROM cash_transactions
            WHERE account_id = %s
            ORDER by transaction_date DESC
            """,
            (account_id,)
        )    
        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()
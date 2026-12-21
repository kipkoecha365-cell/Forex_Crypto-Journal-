

from database.connection import get_connection
from utils.validators import validate_non_empty_text

def add_strategy(name, description=""):

    name = validate_non_empty_text(name)

    connection = get_connection()

    try:

        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO strategies (strategy_name, description)
            VALUES (%s, %s)
            """,
            (name, description)
        )

        connection.commit()

        return cursor.lastrowid

    except Exception:
        connection.rollback()
        raise

    finally:

        cursor.close()
        connection.close()

def get_strategies():
    connection = get_connection()

    try:

        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            "SELECT * FROM strategies ORDER By strategy_name"
        )

        return cursor.fetchall()

    finally:

        cursor.close()
        connection.close()

def add_session(name, description=""):

    name = validate_non_empty_text(name)
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO trading_sessions (session_name, description)
            VALUES (%s,%s)
            """,
            (name, description)
        )

        connection.commit()

        return cursor.lastrowid

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()

def get_sessions():

    connection = get_connection()

    try:

        cursor = connection.cursor(dictionary=True)
        cursor.execute(
            "SELECT * FROM trading_sessions ORDER BY session_name"
        )

        return cursor.fetchall()
    finally:

        cursor.close()
        connection.close()

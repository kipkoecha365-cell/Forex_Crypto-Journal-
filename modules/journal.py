from database.connection import get_connection

def save_journal(
    trade_id,
    entry_reason,
    exit_reason,
    market_conditions,
    lessons_learned
):

    connection = get_connection()

    try:

        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO trade_journal (
            trade_id,
            entry_reason,
            exit_reason,
            market_conditions,
            lessons_learned
            )
            VALUES (%s, %s, %s, %s, %s)
            ON DUPLICATE KEY UPDATE
                entry_reason = VALUES(entry_reason),
                exit_reason = VALUES(exit_reason),
                market_conditions = VALUES(market_conditions),
                lessons_learned = VALUES(lessons_learned)
            """,
            (
                trade_id,
                entry_reason,
                exit_reason,
                market_conditions,
                lessons_learned
            )
            

        )

        connection.commit()

    except Exception:
        connection.rollback()

        raise
    finally:
        cursor.close()
        connection.close()

def get_journal():

    connection = get_connection()

    try:
        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            """
            SELECT
                j.*,
                t.direction,
                t.status,
                a.symbol
            FROM trade_journal j
            JOIN trades t ON j.trade_id = t.trade_id

            JOIN assets a ON t.asset_id = a.asset_id
            ORDER BY j.journal_id DESC
            """
        )

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()

def save_psychology(
    trade_id,
    emotional_state,
    discipline_rating,
    mistake,
    improvement_notes
):
    if not isinstance(discipline_rating, int):
        raise ValueError("Discipline rating must be a whole number.")

    if not 1 <= discipline_rating <= 10:
        raise ValueError("Discipline rating must be between 1 and 10.")

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO psychology_records (
                trade_id,
                emotional_state,
                discipline_rating,
                mistake,
                improvement_notes
            )
            VALUES (%s, %s, %s, %s, %s)
            ON DUPLICATE KEY UPDATE
                emotional_state = VALUES(emotional_state),
                discipline_rating = VALUES(discipline_rating),
                mistake = VALUES(mistake),
                improvement_notes = VALUES(improvement_notes)
            """,
            (
                trade_id,
                emotional_state,
                discipline_rating,
                mistake,
                improvement_notes
            )
        )

        connection.commit()
    except Exception:

        connection.rollback()
        raise

    finally:

        cursor.close()
        connection.close()

def get_psychology_records():
    connection = get_connection()

    try:

        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            """
            SELECT *
            FROM psychology_records
            ORDER BY psychology_id DESC 
            """
        )


        return cursor.fetchall()

    finally:
        cursor.close()
        cursor.close()
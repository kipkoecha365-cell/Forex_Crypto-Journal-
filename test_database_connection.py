from database.connection import get_connection

def test_connection():
    connection = None

    try:
        connection = get_connection()

        if connection.is_connected():
            print("Database connection successful")

            cursor = connection.cursor()
            cursor.execute("SELECT DATABASE()")

            result = cursor.fetchone()

            print("Connected database:", result[0])

            cursor.close()
    except Exception as error:

        print("Database connection failed.")
        print("Error:", error)

    finally:

        if connection is not None and connection.is_connected():
            connection.close()
            print("Database connection closed.")

if __name__ == "__main__":
    test_connection()

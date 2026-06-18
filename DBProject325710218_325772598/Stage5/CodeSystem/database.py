import psycopg2
from psycopg2 import OperationalError
import customtkinter as ctk

# Database Configuration
DB_NAME = "DB4"       # החליפי בשם הדאטה בייס האמיתי מתוך pgAdmin
DB_USER = "TalDelmonte"                # המשתמש ברירת המחדל (שני אם אצלך זה אחרת)
DB_PASSWORD = "T1605dahan"          # החליפי בסיסמה האמיתית שלך ל-pgAdmin
DB_HOST = "localhost"               # נשאר לוקלהוסט
DB_PORT = "5432"                    # פורט ברירת המחדל של PostgreSQL

def get_db_connection():
    """Establishes and returns a connection to the PostgreSQL database."""
    try:
        connection = psycopg2.connect(
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD,
            host=DB_HOST,
            port=DB_PORT
        )
        return connection
    except OperationalError as e:
        # במידה ויש שגיאת חיבור, נקפיץ חלון אזהרה ברור למשתמש
        print(
            f"Database Connection Error: \n"
            f"Please check if pgAdmin is running and credentials are correct.\n"
            f"Details: {e}"
        )
        return None

# בדיקה מהירה של הקובץ כשהוא מורץ ישירות
if __name__ == "__main__":
    print("Testing database connection...")
    conn = get_db_connection()
    if conn:
        print("Success! Connected to SkyBound Database.")
        conn.close()
    else:
        print("Connection failed.")
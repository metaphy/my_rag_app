import sys
import mysql.connector 
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))
from appconfig import DB_CONFIG, COLLECTION_NAME

def test_mysql(): 
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor(dictionary=True)

        # SQL query
        sql = "select count(*) as ct from t_weekly"
        cursor.execute(sql)
        results = cursor.fetchall()

        if not results:
            print("No data found in t_weekly table.")
            return
        else:
            print("Query Success - Count:", results[0]['ct'])
    except mysql.connector.Error as err:
            print(f"Error connecting to MySQL: {err}")
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        # Close connections
        if 'cursor' in locals() and cursor:
            cursor.close()
        if 'conn' in locals() and conn.is_connected():
            conn.close()            


if __name__ == "__main__":
    test_mysql()
import sys
import mysql.connector 
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))
from appconfig import DB_CONFIG

def query_data(): 
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor(dictionary=True)

        # SQL query
        sql = """SELECT id, title, pub_date, category, content 
            FROM t_weekly
            WHERE LENGTH(content) > 200
        """
        cursor.execute(sql)
        results = cursor.fetchall()

        if not results:
            print("No data found in t_weekly table.")
            return
        else:
            print("Query Success - Count:", results[0]['ct'])

        return results    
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

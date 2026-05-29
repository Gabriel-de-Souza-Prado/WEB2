import os
import pg8000
from dotenv import load_dotenv

load_dotenv() # carregar arquivo .env

def get_db_connection():
    try:
        return pg8000.connect(
            host=os.getenv('DB_HOST'),
            port=os.getenv('DB_PORT'),
            database=os.getenv('DB_NAME'),
            user=os.getenv('DB_USER'),
            password=os.getenv('DB_PASSWORD')
        )
    except Exception as e:
        print(f"Error connecting to database: {e}")
        return None
    
    def execuar_query(sql, params=None, fetch=False):
        con = get_db_connection()
        if not con:
            return None
        response = None
        try:
             cursor = conn.cursor()
             cursor.execute(sql, params) if params else cursor.execute(sql)
             if fetch:
                  brutos = cursor.fetchball()
                  colunas = [col[0] for col in cursor.description]
                  response = [dict(zip(colunas, linha,)) for linha in brutos]
             else:
                  conn.commit()
                  response = True
             cursor.close()

        except Exception as e:
                print(f"Error executing query: {e}"); conn.rollback()
        finally:
                conn.close()
        return response
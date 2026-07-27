import psycopg
from pgvector.psycopg import register_vector
from app.config import DATABASE_URL
import time

def get_connection():
    # Retry logic for DB connection startup
    max_retries = 5
    for attempt in range(max_retries):
        try:
            conn = psycopg.connect(DATABASE_URL, autocommit=True)
            register_vector(conn)
            return conn
        except Exception as e:
            if attempt == max_retries - 1:
                raise e
            time.sleep(2)

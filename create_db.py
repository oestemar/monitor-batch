import psycopg2
from db import get_connection

def create_table():
    conn = get_connection()

    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS monitor_result (
        id SERIAL PRIMARY KEY,
        check_time TIMESTAMP,
        site_name VARCHAR(100),
        url TEXT,
        status VARCHAR(20),
        status_code INTEGER,
        keyword_found BOOLEAN
        )
    """)

    conn.commit()
    conn.close()

    print("テーブル作成完了")

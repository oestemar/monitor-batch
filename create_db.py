import psycopg2
from db import get_connection

def create_table():
    conn = get_connection()

    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS monitor_result (
        id SERIAL PRIMARY KEY,
        check_time TIMESTAMPZ,
        site_name VARCHAR(100),
        url TEXT,
        status VARCHAR(20),
        status_code INTEGER,
        keyword_found BOOLEAN,
        response_time DOUBLE PRECISION,
        actual_title VARCHAR(255),
        title_match BOOLEAN,
        error_message VARCHAR(255)
        )
    """)

    conn.commit()
    cur.close()
    conn.close()

    print("テーブル作成完了")

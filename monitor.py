import requests
import psycopg2
from psycopg2.extras import RealDictCursor
import create_db
from db import get_connection
from datetime import datetime
from zoneinfo import ZoneInfo

create_db.create_table()

conn = get_connection()

cur = conn.cursor(cursor_factory=RealDictCursor)

cur.execute("""
    SELECT * 
    FROM monitor_site 
    WHERE active=true
    """)
sites = cur.fetchall()

for site in sites:
    jst_now = datetime.now(ZoneInfo("Asia/Tokyo"))
    r = None
    keywords_found = []
    status = "TIMEOUT"
    
    try:
        r = requests.get(site['url'], timeout=10)

        keywords = [
                keyword.strip() 
                for keyword in site['keyword'].split(",") 
            ]

        keywords_found = [
                keyword
                for keyword in keywords
                if keyword.lower() in r.text.lower()
            ]
        
        if r.status_code == 200:
            status = "OK"
            print(f"OK : {site['site_name']} [{r.status_code}]")
            if keywords_found:
                print(f"Keywords found: {', '.join(keywords_found)}")

        else:
            status = "NG"
            print(f"NG : {site['site_name']} [{r.status_code}]")

    except requests.exceptions.Timeout:
        print(f"TIMEOUT : {site['site_name']}")
        try:
            print("再試行中...")
            r = requests.get(site['url'], timeout=60)
            status = "OK" if r.status_code == 200 else "NG"
            keywords = [
                    keyword.strip() 
                    for keyword in site['keyword'].split(",") 
                ]
            keywords_found = [
                    keyword
                    for keyword in keywords
                    if keyword.lower() in r.text.lower()
                ]
            print(f"再試行成功 : {site['site_name']} [{r.status_code}]")

        except requests.exceptions.Timeout:
            status = "TIMEOUT"
            print(f"TIMEOUT : {site['site_name']} (再試行失敗)")

    finally:
        if r is not None:

            cur.execute(
                """
                INSERT INTO monitor_result
                (
                    check_time,
                    site_name,
                    url,
                    status,
                    status_code,
                    keyword_found
                )
                VALUES
                (
                    %s,
                    %s,
                    %s,
                    %s,
                    %s,
                    %s,
                    %s
                )
                """,
                (
                    jst_now,
                    site["site_name"],
                    site["url"],
                    status,
                    r.status_code if r is not None else None,
                    bool(keywords_found)
                )
            )
        else:
            cur.execute(
                """
                INSERT INTO monitor_result
                (
                    check_time,
                    site_name,
                    url,
                    status,
                    status_code,
                    keyword_found
                )
                VALUES
                (
                    %s,
                    %s,
                    %s,
                    %s,
                    NULL,
                    NULL
                )
                """,
                (
                    jst_now,
                    site["site_name"],
                    site["url"],
                    "TIMEOUT"
                )
            )

conn.commit()
conn.close()
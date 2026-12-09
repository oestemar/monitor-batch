import requests
import psycopg2
from psycopg2.extras import RealDictCursor
import create_db
from db import get_connection
from datetime import datetime
from zoneinfo import ZoneInfo
from bs4 import BeautifulSoup

create_db.create_table()

conn = get_connection()

cur = conn.cursor(cursor_factory=RealDictCursor)

cur.execute("""
    SELECT * 
    FROM monitor_site 
    WHERE active=true
    """)
sites = cur.fetchall()
batch_time = datetime.now(ZoneInfo("Asia/Tokyo"))

for site in sites:
    r = None
    keywords_found = []
    status = "TIMEOUT"
    start_time = datetime.now() 
    response_time = None
    actual_title = None
    title_match = False
    error_message = None

    try:
        r = requests.get(site['url'], timeout=10)
        end_time = datetime.now();
        response_time = (end_time - start_time).total_seconds() * 1000

        keywords = []

        if site['keyword']:
            keywords = [
                    keyword.strip() 
                    for keyword in site['keyword'].split(",") 
                ]

        keywords_found = [
                keyword
                for keyword in keywords
                if keyword.lower() in r.text.lower()
            ]
        
        soup = BeautifulSoup(r.text, 'html.parser')
        actual_title = soup.title.string.strip() if soup.title and soup.title.string.strip() else None
        title_match =  (site['site_name'].lower() in actual_title.lower()) if site['site_name'] and actual_title else False

        if r.status_code == 200:
            status = "OK"
            print(f"OK : {site['site_name']} [{r.status_code}]")
            if keywords_found:
                print(f"Keywords found: {', '.join(keywords_found)}")

        else:
            status = "NG"
            print(f"NG : {site['site_name']} [{r.status_code}]")

    except requests.exceptions.Timeout as e:
        print(f"TIMEOUT : {site['site_name']}")
        error_message = str(e)
        try:
            print("再試行中...")
            r = requests.get(site['url'], timeout=60)
            status = "OK" if r.status_code == 200 else "NG"
            end_time = datetime.now();
            response_time = (end_time - start_time).total_seconds() * 1000
            soup = BeautifulSoup(r.text, 'html.parser')
            actual_title = soup.title.string.strip() if soup.title and soup.title.string.strip() else None
            title_match =  (site['site_name'].lower() in actual_title.lower()) if site['site_name'] and actual_title else False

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

        except requests.exceptions.Timeout as e:
            status = "TIMEOUT"
            end_time = datetime.now()
            response_time = (end_time - start_time).total_seconds() * 1000
            error_message = str(e)
            print(f"TIMEOUT : {site['site_name']} (再試行失敗)")

        except requests.exceptions.ConnectionError as e:
            status = "NG"
            error_message = str(e)
            print(f"CONNECTION ERROR : {site['site_name']}")

    except requests.exceptions.ConnectionError as e:
        status = "NG"
        error_message = str(e)
        print(f"CONNECTION ERROR : {site['site_name']}")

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
                    keyword_found,
                    response_time,
                    actual_title,
                    title_match,
                    error_message
                )
                VALUES
                (
                    %s,
                    %s,
                    %s,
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
                    batch_time,
                    site["site_name"],
                    site["url"],
                    status,
                    r.status_code if r is not None else None,
                    bool(keywords_found),
                    response_time,
                    actual_title,
                    title_match,
                    error_message  # error_message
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
                    keyword_found,
                    response_time,
                    actual_title,
                    title_match,
                    error_message
                )
                VALUES
                (
                    %s,
                    %s,
                    %s,
                    %s,
                    NULL,
                    NULL,
                    NULL,
                    NULL,
                    NULL,
                    %s
                )
                """,
                (
                    batch_time,
                    site["site_name"],
                    site["url"],
                    "TIMEOUT",
                    error_message  # error_message  
                )
            )

conn.commit()
conn.close()
import requests
import psycopg2
import create_db
from db import get_connection

create_db.create_table()

conn = get_connection()

cur = conn.cursor()

sites = [
    {
        "name": "Membership Management System",
        "url": "https://membership-management-system-production.up.railway.app/",
        "keywords": ["あいうえお美術館"]
    },
    {
        "name": "Address Book",
        "url": "https://addressbook-production-d76e.up.railway.app/",
        "keywords": ["会員アドレス帳"]
    },
    {
        "name": "Self Drink Bar System",
        "url": "https://selfdrinkbar-system-production.up.railway.app/",
        "keywords": ["self", "drink", "bar", "system"]
    },
    {
        "name": "Shopping Sight",
        "url": "https://shopping-sight-production.up.railway.app/",
        "keywords": ["shopping", "sight"]
    },
    {
        "name": "Flask-SQLite-nativeSQL",
        "url": "https://db-framework-tests-production.up.railway.app/",
        "keywords": ["flask", "sqlite", "native", "sql"]
    },
    {
        "name": "Flask-SQLite-SQLAlchemy",
        "url": "https://db-framework-tests-production-df88.up.railway.app/",
        "keywords": ["flask", "sqlite", "sqlalchemy"]
    },
    {
        "name": "FastAPI-SQLite-nativeSQL",
        "url": "https://db-framework-tests-production-6106.up.railway.app/",
        "keywords": ["fastapi", "sqlite", "native", "sql"]
    },
    {
        "name": "FastAPI-SQLite-SQLAlchemy",
        "url": "https://db-framework-tests-production-e24c.up.railway.app/",
        "keywords": ["fastapi", "sqlite", "sqlalchemy"]
    },
    {
        "name": "Django-SQLite",
        "url": "https://db-framework-tests-production-63b3.up.railway.app/",
        "keywords": ["django", "sqlite"]
    },
    {
        "name": "Flask-MySQL-native SQL",
        "url": "https://db-framework-tests-production-4880.up.railway.app/",
        "keywords": ["flask", "mysql", "native", "sql"]
    },
    {
        "name": "Flask-MySQL-SQLAlchemy",
        "url": "https://db-framework-tests-production-1d95.up.railway.app/",
        "keywords": ["flask", "mysql", "sqlalchemy"]
    },
    {
        "name": "FastAPI-MySQL-native SQL",
        "url": "https://db-framework-tests-production-47f7.up.railway.app/",
        "keywords": ["fastapi", "mysql", "native", "sql"]
    },
    {
        "name": "FastAPI-MySQL-SQLAlchemy",
        "url": "https://db-framework-tests-production-f397.up.railway.app/",
        "keywords": ["fastapi", "mysql", "sqlalchemy"]
    },
    {
        "name": "Django-MySQL",
        "url": "https://db-framework-tests-production-0604.up.railway.app/",
        "keywords": ["django", "mysql"]
    },
    {
        "name": "Flask-PostgreSQL-native SQL",
        "url": "https://db-framework-tests-production-7533.up.railway.app/",
        "keywords": ["flask", "postgresql", "native", "sql"]
    },
    {
        "name": "Flask-PostgreSQL-SQLAlchemy",
        "url": "https://db-framework-tests-production-70e6.up.railway.app/",
        "keywords": ["flask", "postgresql", "sqlalchemy"]
    },
    {
        "name": "FastAPI-PostgreSQL-native SQL",
        "url": "https://db-framework-tests-production-39bb.up.railway.app/",
        "keywords": ["fastapi", "postgresql", "native", "sql"]
    },
    {
        "name": "FastAPI-PostgreSQL-SQLAlchemy",
        "url": "https://db-framework-tests-production-3a41.up.railway.app/",
        "keywords": ["fastapi", "postgresql", "sqlalchemy"]
    },
    {
        "name": "Flask-PostgreSQL-SQLAlchemy",
        "url": "https://db-framework-tests-production-70e6.up.railway.app/",
        "keywords": ["flask", "postgresql", "sqlalchemy"]
    },
    {
        "name": "Address Book System",
        "url": "https://addressbooksystem-production.up.railway.app/",
        "keywords": ["address", "book", "system"]
    },
    {
        "name": "Smart Time Card",
        "url": "https://smart-time-card.onrender.com/",
        "keywords": ["smart", "time", "card"]
    }

]

for site in sites:
    r = None
    keywords_found = []
    status = "Timeout"
    
    try:
        r = requests.get(site['url'], timeout=10)
        
        keywords_found = [keyword for keyword in site['keywords'] if keyword.lower() in r.text.lower()]

        if r.status_code == 200:
            status = "OK"
            print(f"OK : {site['name']} [{r.status_code}]")
            if keywords_found:
                print(f"Keywords found: {', '.join(keywords_found)}")

        else:
            status = "NG"
            print(f"NG : {site['name']} [{r.status_code}]")

    except requests.exceptions.Timeout:
        print(f"Timeout : {site['name']}")
        try:
            print("再試行中...")
            r = requests.get(site['url'], timeout=60)
            keywords_found = [keyword for keyword in site['keywords'] if keyword.lower() in r.text.lower()]
            print(f"再試行成功 : {site['name']} [{r.status_code}]")

        except requests.exceptions.Timeout:
            status = "Timeout"
            print(f"Timeout : {site['name']} (再試行失敗)")

    finally:
        if r is not None:
            keyword_found = bool(keywords_found)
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
                    NOW(),
                    %s,
                    %s,
                    %s,
                    %s,
                    %s
                )
                """,
                (
                    site["name"],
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
                    NOW(),
                    %s,
                    %s,
                    %s,
                    NULL,
                    NULL
                )
                """,
                (
                    site["name"],
                    site["url"],
                    "Timeout"
                )
            )

conn.commit()
conn.close()
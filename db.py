import psycopg2

def get_connection():
    return psycopg2.connect(
        host="localhost",
        database="portfolio_monitor_db",
        user="postgres",
        password="postgres"
    )
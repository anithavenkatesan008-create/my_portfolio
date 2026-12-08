import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="127.0.0.1",
        port=3306,
        user="root",
        password="Anitha@25",
        database="portfolio_db",
        connection_timeout=5,
        use_pure=True
    )
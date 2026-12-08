
import mysql.connector

print("1. Test started", flush=True)

try:
    print("2. Before connection", flush=True)

    conn = mysql.connector.connect(
        host="127.0.0.1",
        port=3306,
        user="root",
        password="Anitha@25",
        database="portfolio_db",
        connection_timeout=5,
        use_pure=True
    )

    print("3. Connected successfully!", flush=True)
    conn.close()

except Exception as e:
    print("4. ERROR:", repr(e), flush=True)

print("5. Test finished", flush=True)

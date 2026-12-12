import os
import psycopg2
from flask import Flask

app = Flask(__name__)

def connect():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "db"),
        dbname=os.getenv("DB_NAME", "workshop"),
        user=os.getenv("DB_USER", "appuser"),
        password=os.getenv("DB_PASSWORD", "workshop123")
    )

@app.route("/")
def home():
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS visits (
            id SERIAL PRIMARY KEY,
            message TEXT
        )
    """)

    cur.execute(
        "INSERT INTO visits(message) VALUES (%s)",
        ("Hello Docker Compose!",)
    )

    conn.commit()

    cur.execute("SELECT COUNT(*) FROM visits")
    count = cur.fetchone()[0]

    cur.close()
    conn.close()

    return f"Hello from Docker Compose! Visits: {count}"

app.run(host="0.0.0.0", port=5000)

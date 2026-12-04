import logging
import os

import psycopg2
from flask import Flask, jsonify

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("backend")

app = Flask(__name__)


def get_connection():
    # DB_HOST = "db" — мережеве ім'я контейнера з docker-compose
    return psycopg2.connect(
        host=os.environ["DB_HOST"],
        port=os.environ.get("DB_PORT", "5432"),
        dbname=os.environ["POSTGRES_DB"],
        user=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
    )


@app.route("/api/health")
def health():
    return jsonify({"status": "ok"})


@app.route("/api/products")
def products():
    with get_connection() as conn, conn.cursor() as cur:
        cur.execute("SELECT id, name, price FROM products ORDER BY id")
        rows = cur.fetchall()
    log.info("GET /api/products -> %d rows", len(rows))
    return jsonify([{"id": r[0], "name": r[1], "price": float(r[2])} for r in rows])


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

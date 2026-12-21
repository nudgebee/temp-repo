"""Database access for the orders service."""
import os

import psycopg2
import psycopg2.extras


def query(sql, params=()):
    conn = psycopg2.connect(os.environ["ORDERS_DATABASE_URL"])
    try:
        with conn, conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor) as cur:
            cur.execute(sql, params)
            return [dict(row) for row in cur.fetchall()]
    finally:
        conn.close()

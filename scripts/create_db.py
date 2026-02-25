"""Create the MySQL database specified in .env if it doesn't exist.

Usage: python scripts/create_db.py
Requires `pymysql` to be installed.
"""
import os
from dotenv import load_dotenv

load_dotenv()

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_NAME = os.getenv("DB_NAME")

if not all([DB_USER, DB_PASSWORD, DB_HOST, DB_NAME]):
    raise SystemExit("DB_USER, DB_PASSWORD, DB_HOST and DB_NAME must be set in .env")

import pymysql

conn = pymysql.connect(host=DB_HOST, user=DB_USER, password=DB_PASSWORD)
try:
    with conn.cursor() as cur:
        cur.execute(
            "CREATE DATABASE IF NOT EXISTS `{}` CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci".format(DB_NAME)
        )
        print(f"Ensured database '{DB_NAME}' exists on {DB_HOST}.")
    conn.commit()
finally:
    conn.close()

import sqlite3

from config import Config

conn = sqlite3.connect(Config.DB_NAME)
cur = conn.cursor()
cur.execute("CREATE TABLE IF NOT EXISTS recipients (username TEXT PRIMARY KEY)")
conn.commit()

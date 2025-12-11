
import sqlite3
import json
from datetime import datetime

DB_FILE = "autonoma.db"

class NeuralMemory:
    def __init__(self):
        self.conn = sqlite3.connect(DB_FILE, check_same_thread=False)
        self.create_tables()

    def create_tables(self):
        cur = self.conn.cursor()
        
        # LOGS
        cur.execute("""
            CREATE TABLE IF NOT EXISTS logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                source TEXT,
                payload TEXT,
                level TEXT,
                timestamp TEXT
            )
        """)
        
        # CHAT
        cur.execute("""
            CREATE TABLE IF NOT EXISTS chat (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                sender TEXT,
                message TEXT,
                timestamp TEXT
            )
        """)
        
        self.conn.commit()

    def add_log(self, source, payload, level):
        cur = self.conn.cursor()
        ts = datetime.now().isoformat()
        cur.execute("INSERT INTO logs (source, payload, level, timestamp) VALUES (?, ?, ?, ?)",
                    (source, payload, level, ts))
        self.conn.commit()

    def get_logs(self, limit=50):
        cur = self.conn.cursor()
        cur.execute("SELECT source, payload, level, timestamp FROM logs ORDER BY id DESC LIMIT ?", (limit,))
        rows = cur.fetchall()
        # Convert to dict
        return [{"source":r[0], "payload":r[1], "level":r[2], "timestamp":r[3]} for r in rows]

    def add_message(self, sender, message):
        cur = self.conn.cursor()
        ts = datetime.now().isoformat()
        cur.execute("INSERT INTO chat (sender, message, timestamp) VALUES (?, ?, ?)",
                    (sender, message, ts))
        self.conn.commit()

    def get_messages(self, limit=20):
        cur = self.conn.cursor()
        cur.execute("SELECT sender, message, timestamp FROM chat ORDER BY id DESC LIMIT ?", (limit,))
        rows = cur.fetchall()
        return [{"sender":r[0], "message":r[1], "timestamp":r[2]} for r in rows]

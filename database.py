import sqlite3 as sq
from datetime import datetime, timezone

class ChatDatabase:

    def __init__(self):
        self.conn = sq.connect("chat_history.db")
        self.cur = self.conn.cursor()

    def close(self):
        self.conn.close()

    def create_table(self):
        self.cur.execute('''create table if not exists messages(
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            role TEXT NOT NULL,
                            content TEXT NOT NULL,
                            timestamp TEXT)''')
        self.conn.commit()

    def insert_message(self, role, content):
        self.cur.execute("insert into messages (role, content, timestamp) values (?, ?, ?)", (role, content, datetime.now(timezone.utc).isoformat()))
        self.conn.commit()

    def get_history(self):
        self.cur.execute("select role, content from messages order by id")
        return self.cur.fetchall()

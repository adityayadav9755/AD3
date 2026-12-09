import sqlite3 as sq
from datetime import datetime, timezone

class ChatDatabase:

    def __init__(self):
        self.conn = sq.connect("chat_history.db")
        self.cur = self.conn.cursor()
        self.conn.execute("PRAGMA foreign_keys = ON")

    def close(self):
        self.conn.close()

    def create_tables(self):
        self.cur.execute('''create table if not exists conversations(
                                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                                    title TEXT NOT NULL,
                                    system_prompt TEXT,
                                    timestamp TEXT)''')
        
        self.cur.execute('''create table if not exists messages(
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            conversation_id INTEGER NOT NULL,
                            role TEXT NOT NULL,
                            content TEXT NOT NULL,
                            timestamp TEXT,
                            FOREIGN KEY (conversation_id) 
                            REFERENCES conversations(id)
                            ON DELETE CASCADE)''')
        
        self.conn.commit()

    def create_conversation(self, title):
        self.cur.execute("insert into conversations (title, timestamp) values (?, ?)", (title, datetime.now(timezone.utc).isoformat()))
        self.conn.commit()
        return self.cur.lastrowid

    def insert_message(self, cid, role, content):
        self.cur.execute("insert into messages (conversation_id, role, content, timestamp) values (?, ?, ?, ?)", (cid, role, content, datetime.now(timezone.utc).isoformat()))
        self.conn.commit()

    def get_history(self, cid):
        self.cur.execute('''select role, content 
                            from messages 
                            where conversation_id = ?
                            order by id''', (cid,))
        return self.cur.fetchall()

    def get_conversations(self):
        self.cur.execute("select id, title from conversations")
        return self.cur.fetchall()

    def get_system_propmpt(self, cid):
        self.cur.execute("select system_prompt from conversations where id = ?", (cid,))
        if self.cur.fetchone() is not None:
            return self.cur.fetchone()[0]
        else:
            return None

    def update_system_prompt(self, cid, prompt):
        if prompt is not None:
            self.cur.execute("update conversations set system_prompt = ? where id = ?", (prompt, cid))
        else:
            self.cur.execute("update conversations set system_prompt = NULL where id = ?", (cid,))
        self.conn.commit()

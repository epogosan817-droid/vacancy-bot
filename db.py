import sqlite3

conn = sqlite3.connect("vacancies.db")
cursor = conn.cursor()

def init_db():
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS vacancies (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        company TEXT,
        url TEXT
    )
    """)
    conn.commit()

def add_vacancy(title, company, url):
    cursor.execute("""
        INSERT INTO vacancies (title, company, url)
        VALUES (?, ?, ?)
    """, (title, company, url))
    conn.commit()

def get_vacancies():
    cursor.execute("SELECT * FROM vacancies ORDER BY id DESC LIMIT 10")
    return cursor.fetchall()

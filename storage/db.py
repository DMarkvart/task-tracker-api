import sqlite3

DB_NAME = 'tasks.db'


def get_connection():
    return sqlite3.connect(DB_NAME)


def init_db()->None:
    connection = get_connection()

    cursor = connection.cursor()
    cursor.execute("""
                   CREATE TABLE IF NOT EXISTS tasks (
                   ID INTEGER PRIMARY KEY AUTOINCREMENT,
                   title TEXT NOT NULL,
                   priority INTEGER NOT NULL,
                   status TEXT NOT NULL)
                   """)
    connection.commit()
    connection.close()




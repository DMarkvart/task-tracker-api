from .db import get_connection


def clear_tasks_db() -> None:
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""DELETE FROM tasks""")
    connection.commit()
    connection.close()


def create_task_db(title: str, priority: int, status: str = "todo") -> int:
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
    INSERT INTO tasks (title, priority, status)
    VALUES (?, ?, ?)
        """, (title, priority, status))

    connection.commit()
    task_id = cursor.lastrowid
    connection.close()

    return task_id


def get_all_tasks_db() -> list[dict]:
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""SELECT * FROM tasks""")
    rows = cursor.fetchall()
    connection.close()

    tasks = []
    for row in rows:
        task = {
            "id": row[0],
            "title": row[1],
            "priority": row[2],
            "status": row[3]
        }
        tasks.append(task)

    return tasks

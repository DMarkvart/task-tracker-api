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


def get_task_by_id_db(task_id: int) -> dict | None:
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""SELECT * FROM tasks WHERE id = ?""", (task_id,))
    row = cursor.fetchone()
    connection.close()

    if row is None:
        return None

    task = {
        "id": row[0],
        "title": row[1],
        "priority": row[2],
        "status": row[3]
    }

    return task


def delete_task_by_id_db(task_id: int) -> bool:
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""DELETE FROM tasks WHERE id = ?""", (task_id,))
    connection.commit()

    row_count = cursor.rowcount
    connection.close()

    return row_count == 1


def mark_task_done_db(task_id: int) -> dict | None:
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""SELECT * FROM tasks WHERE id = ?""", (task_id,))
    row = cursor.fetchone()

    if row is None:
        return None

    if row[3] == "done":
        return {"id": row[0], "title": row[1], "priority": row[2], "status": row[3]}

    cursor.execute("""UPDATE tasks SET status = ? WHERE id = ?""", ("done", task_id))
    connection.commit()

    cursor.execute("""SELECT * FROM tasks WHERE id = ?""", (task_id,))
    row = cursor.fetchone()
    connection.close()

    task = {"id": row[0], "title": row[1], "priority": row[2], "status": row[3]}
    return task


def get_tasks_stats_db() -> dict:
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""SELECT COUNT(*) FROM tasks""")
    total = cursor.fetchone()[0]

    cursor.execute("""SELECT COUNT(*) FROM tasks WHERE status = 'done'""")
    done = cursor.fetchone()[0]

    todo = total - done
    connection.close()

    return {"total":total,
            "done":done,
            "todo":todo}
from storage.tasks_storage import (create_task_db,
                                   get_all_tasks_db, get_task_by_id_db,
                                   delete_task_by_id_db,
                                   mark_task_done_db,
                                   get_tasks_stats_db)

_tasks: dict[int, dict] = {}
_task_id = 1


def create_task(payload: dict) -> dict:
    task_id = create_task_db(
        title=payload["title"],
        priority=payload["priority"],
        status="todo"
    )

    task = {
        "id": task_id,
        "title": payload["title"],
        "priority": payload["priority"],
        "status": "todo"
    }

    return task


def get_tasks() -> list[dict]:
    return get_all_tasks_db()


def get_task_by_id(task_id: int) -> dict | None:
    return get_task_by_id_db(task_id)


def delete_task(task_id: int) -> bool:
    return delete_task_by_id_db(task_id)


def mark_done(task_id: int) -> dict | None:
    return mark_task_done_db(task_id)


def get_stats() -> dict:
    return get_tasks_stats_db()


def update_task(task_id: int, payload: dict) -> dict | None:
    task = _tasks.get(task_id)

    if task is None:
        return None

    if "title" in payload:
        task["title"] = payload["title"]

    if "priority" in payload:
        task["priority"] = payload["priority"]

    return task

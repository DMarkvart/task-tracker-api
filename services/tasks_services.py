from storage.tasks_storage import create_task_db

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


def get_tasks(status: str | None = None) -> list[dict]:
    list_tasks = list(_tasks.values())
    if status is None:
        return list_tasks

    return [task for task in list_tasks if task["status"] == status]


def get_task_by_id(task_id: int) -> dict | None:
    return _tasks.get(task_id)


def delete_task(task_id: int) -> bool:
    if task_id not in _tasks:
        return False

    del _tasks[task_id]
    return True


def mark_done(task_id: int):
    task = _tasks.get(task_id)

    if task is None:
        return "not_found"
    elif task["status"] == "done":
        return "already_done"

    task["status"] = "done"
    return task


def get_stats() -> dict:
    tasks = list(_tasks.values())
    total = len(tasks)
    todo = 0
    done = 0

    for task in tasks:
        if task["status"] == "done":
            done += 1
        else:
            todo += 1

    return {
        "total": total,
        "todo": todo,
        "done": done,
    }


def update_task(task_id: int, payload: dict) -> dict | None:
    task = _tasks.get(task_id)

    if task is None:
        return None

    if "title" in payload:
        task["title"] = payload["title"]

    if "priority" in payload:
        task["priority"] = payload["priority"]

    return task

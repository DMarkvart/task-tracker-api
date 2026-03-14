_tasks: dict[int, dict] = {}
_task_id = 1


def create_task(payload: dict) -> dict:
    global _task_id, _tasks

    task_id = _task_id
    _task_id = _task_id + 1

    task = {
        "id": task_id,
        "title": payload["title"],
        "priority": payload["priority"],
        "status": "todo"
    }

    _tasks[task_id] = task

    return task


def get_tasks(status: str | None = None) -> list[dict]:
    list_tasks = list(_tasks.values())
    if status is None:
        return list_tasks

    return [task for task in list_tasks if task["status"] == status]



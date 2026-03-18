from fastapi import APIRouter, status, HTTPException

from services.tasks_services import create_task, get_tasks, get_task_by_id, delete_task, mark_done, get_stats, update_task
from schemas.task import TaskCreate, TaskResponse, TaskStatus, TaskUpdate

router = APIRouter(prefix="/tasks", tags=["tasks"])

@router.post("", status_code=status.HTTP_201_CREATED, response_model=TaskResponse)
async def create(payload: TaskCreate) -> TaskResponse:
    task= create_task({"title":payload.title, "priority":payload.priority})

    return TaskResponse(**task)

@router.get("/stats", status_code=status.HTTP_200_OK)
def stats() -> dict:
    return get_stats()


@router.get("", response_model=list[TaskResponse])
async def get_all(status_task: TaskStatus | None = None) -> list[dict]:

    tasks = get_tasks(status_task.value if status_task is not None else None)
    return [task for task in tasks]


@router.get("/{task_id}", status_code=status.HTTP_200_OK,response_model=TaskResponse)
async def get_one(task_id: int) -> TaskResponse:
    task = get_task_by_id(task_id)
    if task is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="task not found.")

    return TaskResponse(**task)


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_one(task_id: int) -> None:
    ok = delete_task(task_id)

    if not ok:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Not delete. Task not found task by id.")
    return None


@router.post("/{task_id}/done", response_model=TaskResponse)
async def done(task_id: int) -> TaskResponse:
    result = mark_done(task_id)
    if result == "not_found":
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="task not found.")
    if result == "already_done":
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="task is already done.")

    return TaskResponse(**result)

@router.patch("/{task_id}", response_model=TaskResponse)
async def update(task_id: int, payload: TaskUpdate) -> TaskResponse:
    data = payload.model_dump(exclude_none=True)

    if not data:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Not fields to update.")

    task = update_task(task_id, data)

    if task is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="task not found for update.")

    return TaskResponse(**task)

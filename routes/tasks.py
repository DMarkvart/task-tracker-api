from fastapi import APIRouter, status, Body, HTTPException
from validators.tasks_validate import validate_tasks
from validators.status_validate import validate_status
from services.tasks_services import create_task, get_tasks

router = APIRouter(prefix="/tasks",tags=["tasks"])

@router.post("", status_code=status.HTTP_201_CREATED)
async def create(payload:dict = Body(...)):
    data = validate_tasks(payload)

    return create_task(data)

@router.get("", status_code=status.HTTP_200_OK)
async def get_all(payload:str|None = None):
    status = validate_status(payload)
    return get_tasks(status)
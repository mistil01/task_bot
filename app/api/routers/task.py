from http.client import HTTPException

from fastapi import APIRouter, status, Depends

from app.api.dependencies import get_task_service
from app.schemas.task import Task_Schema, Task_Create_Schema, Task_Update_Schema
from app.services.task import TaskService, TaskNotFound

router = APIRouter(prefix="/tasks")



@router.get("")
def read_tasks(task_service: TaskService = Depends(get_task_service))->list[Task_Schema]:
    return task_service.list_tasks()

@router.post("", status_code=status.HTTP_201_CREATED)
def create_tasks(
        payload: Task_Create_Schema,
        task_service: TaskService = Depends(get_task_service)
)->Task_Schema:
    return task_service.create_task(task_create= payload)

@router.patch("/{task_id}")
def update_task(
        task_id: str,
        payload: Task_Update_Schema,
        task_service: TaskService = Depends(get_task_service)
) ->Task_Schema:
    try:
        return task_service.update_task(task_id = task_id, task_update= payload)
    except TaskNotFound:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)

@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: str, task_service: TaskService = Depends(get_task_service)) -> None:
    try:
        return task_service.delete_task(task_id = task_id)
    except TaskNotFound:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)

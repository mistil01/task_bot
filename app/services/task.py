from sqlalchemy.orm import Session
from typing import List

from app.cache.redis import RedisCasheBackend
from app.core.config import get_settings
from app.repositories.task import TaskRepository
from app.schemas.task import Task_Schema, Task_Create_Schema, Task_Update_Schema


settings = get_settings()


class TaskNotFound(Exception):
    """"Task Not Found"""


class TaskService:
    def __init__(self,
        db: Session,
    )-> None:
        self.db = db
        self.task_repository = TaskRepository(db)
        self.cache = RedisCasheBackend(settings.redis_url, settings.cache_till_seconds)


    def list_tasks(self) -> List[Task_Schema]:
        cached_task =  self.cache.get(settings.cache_task_key)
        if cached_task is not None:
            return cached_task

        tasks_orm = self.task_repository.get_all()

        tasks_read = [Task_Schema.model_validate(task) for task in tasks_orm]
        tasks_for_cache = [task.model_dump() for task in tasks_read]
        self.cache.set(settings.cache_task_key, tasks_for_cache)

        return tasks_read

    def create_task(self, task_create: Task_Create_Schema) -> Task_Schema:
        self.cache.delete(settings.cache_task_key)

        task_orm = self.task_repository.create(title=task_create.title)
        self.db.commit()
        return Task_Schema.model_validate(task_orm)

    def update_task(self, task_id: str, task_update: Task_Update_Schema) -> Task_Schema:
        self.cache.delete(settings.cache_task_key)


        task_for_update = self.task_repository.get_by_id(task_id=task_id)
        if not task_for_update:
            raise TaskNotFound(f"Task with id  is {task_id} not found")

        if task_update.title is not None:
            task_for_update.title = task_update.title
        if task_update.completed is not None:
            task_for_update.completed = task_update.completed

        self.db.commit()

        return Task_Schema.model_validate(task_for_update)

    def delete_task(self, task_id: str) -> Task_Schema:
        self.cache.delete(settings.cache_task_key)


        task_for_delete = self.task_repository.get_by_id(task_id=task_id)
        if not task_for_delete:
            raise TaskNotFound(f"Task with id {task_id} not found")
        self.task_repository.delete(task_for_delete)
        self.db.commit()
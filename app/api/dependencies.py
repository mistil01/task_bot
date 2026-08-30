from fastapi.params import Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.services.category import CategoryService
from app.services.task import TaskService


def get_task_service(db: Session = Depends(get_db)):
    """function for INJECTION DEPENDENCIES DEF GET_TASK_SERVICE"""
    return TaskService(db)

def get_category_service(db: Session = Depends(get_db)):
    """function for INJECTION DEPENDENCIES DEF GET_CATEGORY_SERVICE"""
    return CategoryService(db)

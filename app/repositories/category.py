from pydoc import describe
from typing import List

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.category import CategoryORM


class CategoryRepository:
    def __init__(self, db: Session)-> None:
        self.db = db

    def get_all(self) -> List[CategoryORM]:
        return self.db.scalars(select(CategoryORM)).all()

    def get_by_id(self, category_id: str) -> CategoryORM:
        return self.db.get(CategoryORM, category_id)

    def create(self, title: str, description:str | None = None) -> CategoryORM:
        new_category = CategoryORM(title=title, description=description)

        self.db.add(new_category)
        return new_category


    def delete(self, orm_obj: CategoryORM) -> None:
        self.db.delete(orm_obj)


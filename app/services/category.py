from sqlalchemy.orm import Session

from typing import List

from app.cache.redis import RedisCasheBackend
from app.core.config import get_settings
from app.repositories.category import CategoryRepository
from app.schemas.category import Category_Schema, Category_Create_Schema, Category_Update_Schema

settings = get_settings()

class Category_Not_Found(Exception):
    """"Category Not Found"""


class CategoryService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.category_category = CategoryRepository(db)
        self.cache = RedisCasheBackend(settings.redis_url, settings.cache_till_seconds)

    def list_categories(self) -> List[Category_Schema]:
        cached_category = self.cache.get(settings.cache_category_key)
        if cached_category is not None:
            return cached_category

        caterogy_orm = self.category_category.get_all()

        category_read =  [Category_Schema.model_validate(caterogy) for caterogy in caterogy_orm]
        category_for_cache = [category.model_dump() for category in category_read]
        self.cache.set(settings.cache_category_key, category_for_cache)

        return category_read

    def create_category(self, сategory_create: Category_Create_Schema) -> Category_Schema:
        self.cache.delete(settings.cache_category_key)

        category_orm = self.category_category.create(title=сategory_create.title, description= сategory_create.description)
        self.db.commit()
        return Category_Schema.model_validate(category_orm)




    def update_category(self, category_id: str, category_update: Category_Update_Schema) -> Category_Schema:
        self.cache.delete(settings.cache_category_key)



        category_for_update = self.category_category.get_by_id(category_id=category_id)
        if not category_for_update:
            raise Category_Not_Found(f"Category with id  is {category_id} not found")

        if category_update.title is not None:
            category_for_update.title = category_update.title
        if category_update.description is not None:
            category_for_update.description = category_update.description

        self.db.commit()
        return Category_Schema.model_validate(category_for_update)

    def delete_category(self, category_id: str) -> Category_Schema:
        self.cache.delete(settings.cache_category_key)


        category_for_delete= self.category_category.get_by_id(category_id=category_id)
        if not category_for_delete:
            raise Category_Not_Found(f"Category with id  is {category_id} not found")
        self.category_category.delete(category_for_delete)
        self.db.commit()
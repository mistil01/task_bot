from http.client import HTTPException

from fastapi import APIRouter, status, Depends

from app.api.dependencies import get_category_service
from app.schemas.category import Category_Schema, Category_Create_Schema, Category_Update_Schema
from app.services.category import CategoryService, Category_Not_Found

router = APIRouter(prefix="/categories")



@router.get("")
def read_categories(category_service: CategoryService = Depends(get_category_service))->list[Category_Schema]:
    return category_service.list_categories()

@router.post("", status_code=status.HTTP_201_CREATED)
def create_categories(
        payload: Category_Create_Schema,
        category_service: CategoryService = Depends(get_category_service)
)->Category_Schema:
    return category_service.create_category(сategory_create= payload)

@router.patch("/{category_id}")
def update_categories(
        category_id: str,
        payload: Category_Update_Schema,
        category_service: CategoryService = Depends(get_category_service)
) -> Category_Schema:
    try:
        return category_service.update_category(category_id = category_id, category_update= payload)
    except Category_Not_Found:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found")

@router.delete("/{category_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_categories(category_id: str, category_service: CategoryService = Depends(get_category_service)) -> None:
    try:
        return category_service.delete_category(category_id = category_id)
    except Category_Not_Found:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
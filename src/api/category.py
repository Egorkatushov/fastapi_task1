from fastapi import APIRouter, status
from typing import List

# Исправленный импорт - убираем 'src.' так как мы уже внутри модуля
from ..schemas.category import CategoryResponse, CategoryCreate, CategoryUpdate

router = APIRouter()


@router.post('/categories/', response_model=CategoryResponse, status_code=status.HTTP_201_CREATED)
async def create_category(category: CategoryCreate):
    # Пока просто возвращаем то же самое (заглушка)
    return {"message": "Create category endpoint", "data": category}


@router.get('/categories/', response_model=List[CategoryResponse], status_code=status.HTTP_200_OK)
async def get_all_categories():
    # Заглушка
    return []


@router.get('/categories/{category_id}', response_model=CategoryResponse, status_code=status.HTTP_200_OK)
async def get_category(category_id: int):
    # Заглушка
    return {"id": category_id, "message": f"Get category {category_id}"}


@router.put('/categories/{category_id}', response_model=CategoryResponse, status_code=status.HTTP_200_OK)
async def update_category(category_id: int, category_update: CategoryUpdate):
    # Заглушка
    return {"id": category_id, "message": "Update category", "data": category_update}


@router.delete('/categories/{category_id}', status_code=status.HTTP_204_NO_CONTENT)
async def delete_category(category_id: int):
    # Заглушка
    return None
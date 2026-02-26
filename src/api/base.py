from fastapi import APIRouter, status

router = APIRouter()


@router.get("/hello_world", status_code=status.HTTP_200_OK)
async def get_hello_world() -> dict:
    return {"text": "Hello, World!"}
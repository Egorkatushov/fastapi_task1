from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from src.api.user import router as user_router
from src.api.post import router as post_router
from src.api.category import router as category_router
from src.api.comment import router as comment_router
from src.api.base import router as base_router


def create_app() -> FastAPI:
    app = FastAPI(
        title="Blog API",
        description="API для блога",
        version="1.0.0",
        root_path="/api/v1"
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(router=base_router, prefix="/base", tags=["Base"])
    app.include_router(router=user_router, prefix="/api", tags=["Users"])
    app.include_router(router=post_router, prefix="/api", tags=["Posts"])
    app.include_router(router=category_router, prefix="/api", tags=["Categories"])
    app.include_router(router=comment_router, prefix="/api", tags=["Comments"])

    return app
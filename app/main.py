from fastapi import FastAPI

from app.core.settings import settings
from app.routes.user_routes import users_router
from scalar_fastapi import get_scalar_api_reference

app = FastAPI(
    title=settings.APP_NAME,
    docs_url=settings.DOCS_URL,
    redoc_url=settings.REDOC_URL,
    openapi_url=settings.OPENAPI_URL,
    scalar_url=settings.SCALAR_URL,
)

app.include_router(users_router)


@app.get("/")
def read_root():
    return {"message": "Welcome to FastAPI with SQLModel!"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.get("/scalar")
def get_scalar():
    return get_scalar_api_reference(
        title=settings.APP_NAME,
        openapi_url=settings.OPENAPI_URL,
    )

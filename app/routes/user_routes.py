from fastapi import APIRouter, Depends
from sqlmodel import Session

from app.models.engine import db_session
from app.services.user_service import get_users

users_router = APIRouter()


@users_router.get("/")
def get_users_api(db: Session = Depends(db_session)):
    return get_users(db)

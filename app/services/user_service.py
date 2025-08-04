from sqlmodel import Session, select

from app.models.database import User
from app.schema.user import UserCreate


def create_user(db_session: Session, user: UserCreate):
    new_user = User(**user.model_dump())

    db_session.add(new_user)
    db_session.commit()
    db_session.refresh(new_user)
    return new_user


def get_user(db_session: Session, user_id: str):
    return db_session.exec(select(User).where(User.id == user_id)).first()


def get_users(db_session: Session):
    return db_session.exec(select(User)).all()

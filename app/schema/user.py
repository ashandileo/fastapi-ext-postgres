from sqlmodel import SQLModel

from app.models.database import Post


class UserCreate(SQLModel):
    full_name: str
    email: str
    password: str


class UserRead(SQLModel):
    id: str
    full_name: str
    email: str
    posts: list["Post"] = []

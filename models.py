from pydantic import BaseModel

class UserCreate(BaseModel):
    name: str
    email: str


class Users(BaseModel):
    id: int
    name: str
    email: str
    createdAt: str
from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
import uuid
from app.models.user import UserModelEnvironment, UserModelDomain


class UserResponse(BaseModel):
    id: uuid.UUID
    login: str
    project_id: uuid.UUID
    env: UserModelEnvironment
    domain: UserModelDomain
    created_at: datetime
    locktime: datetime | None
    is_locked: bool

    model_config = {"from_attributes": True}


class UserListResponse(BaseModel):
    users: list[UserResponse]


class UserCreate(BaseModel):
    login: str
    password: str = Field(min_length=8)
    project_id: uuid.UUID
    env: UserModelEnvironment
    domain: UserModelDomain


class UserUpdate(BaseModel):
    password: str | None = Field(None, min_length=8)
    env: UserModelEnvironment | None = None
    domain: UserModelDomain | None = None

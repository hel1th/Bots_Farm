import uuid
from typing import Optional

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.models.user import UserModelDomain, UserModelEnvironment
from app.repository.user import UserRepo
from app.schemas.user import UserCreate, UserListResponse, UserResponse, UserUpdate
from app.service.user import UserService

router = APIRouter(prefix="/users", tags=["users"])


def get_user_service(db: AsyncSession = Depends(get_db)) -> UserService:
    repo = UserRepo(db=db)
    return UserService(repo=repo)


@router.post(
    "/",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Создание пользователя",
)
async def create_user(
    user_data: UserCreate,
    service: UserService = Depends(get_user_service),
):
    return await service.create_user(user_data=user_data)


@router.get(
    "/{user_id}",
    response_model=UserResponse,
    summary="Получение данных пользователя",
)
async def get_user(
    user_id: uuid.UUID,
    service: UserService = Depends(get_user_service),
):
    return await service.get_user(user_id=user_id)


@router.get(
    "/",
    response_model=UserListResponse,
    summary="Получение данных о всех пользователях",
)
async def list_users(
    off: int = Query(0, ge=0),
    lim: int = Query(100, ge=1, le=1000),
    env: Optional[UserModelEnvironment] = None,
    domain: Optional[UserModelDomain] = None,
    project_id: Optional[uuid.UUID] = None,
    service: UserService = Depends(get_user_service),
):
    return await service.list_users(
        off=off,
        lim=lim,
        env=env,
        domain=domain,
        project_id=project_id,
    )

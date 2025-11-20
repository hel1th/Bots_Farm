import uuid
from datetime import datetime
from typing import Optional

from passlib.context import CryptContext
from sqlalchemy import delete

from app.core.exceptions import (
    NotLockedException,
    AlreadyLockedException,
    NotFoundException,
    AlreadyExistsException,
)
from app.models.user import UserModel, UserModelDomain, UserModelEnvironment
from app.repository.user import UserRepo
from app.schemas.user import UserCreate, UserListResponse, UserResponse, UserUpdate

hash_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


class UserService:
    def __init__(self, repo: UserRepo):
        self.repository = repo

    def _hash_password(self, password: str) -> str:
        return hash_context.hash(password)

    def _verify_password(self, input_password: str, hashed_password):
        return hash_context.verify(input_password, hashed_password)

    async def create_user(self, user_data: UserCreate) -> UserResponse:
        user_exists = await self.repository.get_by_login(user_data.login)
        if user_exists:
            raise AlreadyExistsException

        user = UserModel(
            login=user_data.login,
            password=self._hash_password(user_data.password),
            project_id=user_data.project_id,
            domain=user_data.domain,
            env=user_data.env,
        )

        created_user = self.repository.create(user)

        return UserResponse.model_validate(created_user)

    async def get_user(self, user_id: uuid.UUID) -> Optional[UserResponse]:
        found_user = await self.repository.get_by_id(user_id)

        if not found_user:
            raise NotFoundException

        return UserResponse.model_validate(found_user)

    async def list_users(
        self,
        off: int = 0,
        lim: int = 50,
        env: Optional[UserModelEnvironment] = None,
        domain: Optional[UserModelDomain] = None,
        project_id: Optional[uuid.UUID] = None,
    ) -> UserListResponse:
        users = await self.repository.get_list(
            off=off,
            lim=lim,
            env=env,
            domain=domain,
            project_id=project_id,
        )

        return UserListResponse(
            users=[UserResponse.model_validate(user) for user in users]
        )

    async def update_user(
        self, user_id: uuid.UUID, user_data: UserUpdate
    ) -> UserResponse:
        user = await self.repository.get_by_id(user_id)
        if not user:
            raise NotFoundException

        if user_data.password:
            user.password = self._hash_password(user_data.password)
        if user_data.env:
            user.env = user_data.env
        if user_data.domain:
            user.domain = user_data.domain

        updated_user = await self.repository.update(user)
        return UserResponse.model_validate(updated_user)

    async def delete_user(self, user_id: uuid.UUID) -> None:
        deleted = await self.repository.delete(user_id)

        if not deleted:
            raise NotFoundException
        return

    async def lock_user(self, user_id: uuid.UUID) -> UserResponse:
        user = await self.repository.get_by_id(user_id)
        if not user:
            raise NotFoundException

        if user.is_locked:
            raise AlreadyLockedException

        user.locktime = datetime.now()

        locked_user = await self.repository.update(user)

        return UserResponse.model_validate(locked_user)

    async def unlock_user(self, user_id: uuid.UUID) -> UserResponse:
        user = await self.repository.get_by_id(user_id)
        if not user:
            raise NotFoundException

        if not user.is_locked:
            raise NotLockedException

        user.locktime = None

        unlocked_user = await self.repository.update(user)

        return UserResponse.model_validate(unlocked_user)

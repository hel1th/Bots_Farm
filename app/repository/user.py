import uuid
from typing import Optional

from sqlalchemy import delete, select, update
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import UserModel, UserModelDomain, UserModelEnvironment


class UserRepo:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, user: UserModel) -> UserModel:
        self.db.add(user)
        await self.db.commit()
        await self.db.refresh(user)

        return user

    async def get_by_id(self, user_id: uuid.UUID) -> Optional[UserModel]:
        res = await self.db.execute(select(UserModel).where(UserModel.id == user_id))

        return res.scalar_one_or_none()

    async def get_by_login(self, login: str) -> Optional[UserModel]:
        res = await self.db.execute(select(UserModel).where(UserModel.login == login))

        return res.scalar_one_or_none()

    async def get_list(
        self,
        off: int = 0,
        lim: int = 50,
        env: Optional[UserModelEnvironment] = None,
        domain: Optional[UserModelDomain] = None,
        project_id: Optional[uuid.UUID] = None,
    ) -> list[UserModel]:
        query = select(UserModel)

        if env:
            query = query.filter(UserModel.env == env)
        if domain:
            query = query.filter(UserModel.domain == domain)
        if project_id:
            query = query.filter(UserModel.project_id == project_id)

        query = query.offset(off).limit(lim).order_by(UserModel.created_at.desc())

        users = await self.db.execute(query)
        return list(users.scalars().all())

    async def update(self, user: UserModel) -> UserModel:
        self.db.add(user)
        await self.db.commit()
        await self.db.refresh(user)
        return user

    async def delete(self, user_id: uuid.UUID) -> bool:
        result = await self.db.execute(
            delete(UserModel).where(UserModel.id == user_id).returning(UserModel.id)
        )
        deleted = result.scalar()
        await self.db.commit()
        return deleted is not None

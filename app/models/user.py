from sqlalchemy import Column, Index, String, DateTime, Enum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.core.database import Base
import uuid
import enum


class UserModelEnvironment(str, enum.Enum):
    PROD = "PROD"
    PREPROD = "PREPROD"
    STAGE = "STAGE"


class UserModelDomain(str, enum.Enum):
    CANARY = "CANARY"
    REGULAR = "REGULAR"


class UserModel(Base):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    created_at = Column(DateTime, server_default=func.now(), default=func.now())
    login = Column(String(255), unique=True)
    password = Column(String(255), nullable=False)
    project_id = Column(UUID(as_uuid=True), nullable=False)
    env = Column(Enum(UserModelEnvironment, name="env_enum"), nullable=False)
    domain = Column(Enum(UserModelDomain, name="domain_enum"), nullable=False)
    locktime = Column(DateTime, nullable=False)

    __table_args__ = (
        Index("idx_project_env", "project_id", "env"),
        Index("idx_env_domain", "env", "domain"),
    )

    def __repr__(self) -> str:
        return (
            f"<User {self.login}>\n"
            f"login: {self.login}\n"
            f"project_id: {self.project_id}\n"
            f"env: {self.env}\n"
            f"domain: {self.domain}>"
        )

    @property
    def is_locked(self) -> bool:
        return self.locktime is not None

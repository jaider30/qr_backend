from datetime import datetime, timezone
from enum import Enum
from typing import Optional, List
from uuid import UUID, uuid4

from sqlmodel import SQLModel, Field, Relationship, Column, UniqueConstraint
from sqlalchemy import String, Boolean, DateTime, func


# ---------------------------------------------------------------------------
# Enum de Roles
# ---------------------------------------------------------------------------
class Roles(str, Enum):
    ADMIN = "ADMIN"
    CLIENT = "CLIENT"


# ---------------------------------------------------------------------------
# Rol
# ---------------------------------------------------------------------------
class Rol(SQLModel, table=True):
    __tablename__ = "rol"

    id: Optional[int] = Field(default=None, primary_key=True)
    name: Roles = Field(sa_column=Column(String(20), unique=True, nullable=False))
    state: bool = Field(default=True, sa_column=Column(Boolean, nullable=False, server_default="1"))

    # Relaciones
    permissions_links: List["RolPermission"] = Relationship(back_populates="rol")
    users: List["User"] = Relationship(back_populates="rol")


# ---------------------------------------------------------------------------
# Permission
# ---------------------------------------------------------------------------
class Permission(SQLModel, table=True):
    __tablename__ = "permission"

    id: Optional[int] = Field(default=None, primary_key=True)
    description: str = Field(sa_column=Column(String(255), unique=True, nullable=False))
    state: bool = Field(default=True, sa_column=Column(Boolean, nullable=False, server_default="1"))

    roles_links: List["RolPermission"] = Relationship(back_populates="permission")


# ---------------------------------------------------------------------------
# RolPermission (Join Table)
# ---------------------------------------------------------------------------
class RolPermission(SQLModel, table=True):
    __tablename__ = "rol_permission"
    __table_args__ = (
        UniqueConstraint("rol_id", "permission_id", name="id_rol_permission"),
    )

    id: Optional[int] = Field(default=None, primary_key=True)

    rol_id: int = Field(foreign_key="rol.id")
    permission_id: int = Field(foreign_key="permission.id")

    rol: Rol = Relationship(back_populates="permissions_links")
    permission: Permission = Relationship(back_populates="roles_links")


# ---------------------------------------------------------------------------
# User
# ---------------------------------------------------------------------------
class User(SQLModel, table=True):
    __tablename__ = "user"

    id: UUID = Field(default_factory=uuid4, sa_column=Column(String(36), primary_key=True, index=True))
    profile_picture: Optional[str] = Field(default=None, sa_column=Column(String(500), nullable=True))
    email: str = Field(sa_column=Column(String(255), unique=True, nullable=False, index=True))
    password: str = Field(sa_column=Column(String(255), nullable=False))
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        sa_column=Column(DateTime(timezone=True), server_default=func.now(), nullable=False),
    )
    state: bool = Field(default=True, sa_column=Column(Boolean, nullable=False, server_default="1"))

    rol_id: int = Field(foreign_key="rol.id", index=True)
    rol: Rol = Relationship(back_populates="users")
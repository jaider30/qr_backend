from typing import Optional
from uuid import UUID
from datetime import datetime
from sqlmodel import SQLModel
from pydantic import BaseModel, EmailStr


# ---------------------------------------------------------------------------
# Rol
# ---------------------------------------------------------------------------
class RolRead(SQLModel):
    id: int
    name: str
    state: bool


# ---------------------------------------------------------------------------
# User
# ---------------------------------------------------------------------------
class UserBase(SQLModel):
    email: str
    profile_picture: Optional[str] = None
    rol_id: Optional[int] = None 


class UserCreate(UserBase):
    password: str
    confirm_password: str 

class UserRead(UserBase):
    id: UUID
    created_at: datetime
    state: bool
    rol: Optional[RolRead] = None

# Esquemas de Autenticación
class Login(BaseModel):
    email: EmailStr
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

from typing import Optional
from uuid import UUID
from datetime import datetime
from sqlmodel import SQLModel
from pydantic import BaseModel, EmailStr


# ---------------------------------------------------------------------------
# Rol
# ---------------------------------------------------------------------------
class RolRead(SQLModel):
    id: int
    name: str
    state: bool


# ---------------------------------------------------------------------------
# User
# ---------------------------------------------------------------------------
class UserBase(SQLModel):
    email: str
    profile_picture: Optional[str] = None
    rol_id: Optional[int] = None 


class UserCreate(UserBase):
    password: str
    confirm_password: str 

class UserRead(UserBase):
    id: UUID
    created_at: datetime
    state: bool
    rol: Optional[RolRead] = None

# Esquemas de Autenticación
class Login(BaseModel):
    email: EmailStr
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


from typing import Optional
from uuid import UUID
from datetime import datetime
from sqlmodel import SQLModel
from pydantic import BaseModel, EmailStr


# ---------------------------------------------------------------------------
# Rol
# ---------------------------------------------------------------------------
class RolRead(SQLModel):
    id: int
    name: str
    state: bool


# ---------------------------------------------------------------------------
# User
# ---------------------------------------------------------------------------
class UserBase(SQLModel):
    email: str
    profile_picture: Optional[str] = None
    rol_id: Optional[int] = None 


class UserCreate(UserBase):
    password: str
    confirm_password: str 

class UserRead(UserBase):
    id: UUID
    created_at: datetime
    state: bool
    rol: Optional[RolRead] = None

# Esquemas de Autenticación
class Login(BaseModel):
    email: EmailStr
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    profile_picture: Optional[str] = None
    password: Optional[str] = None
    





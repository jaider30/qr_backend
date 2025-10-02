from database import engine_connect
from sqlmodel import Session, Field, SQLModel, select
from backend.qr.models.qrmodel import User, Rol, Roles
from typing import Optional, List, Annotated
from fastapi import Depends
from backend.security.auth import hash_password

def create_db_tables():
    SQLModel.metadata.create_all(engine_connect())


def get_session():
    with Session(engine_connect()) as session:
        yield session


def seed_data():
    with Session(engine_connect()) as session:
        # Crear roles si no existen
        for role_name in [Roles.ADMIN, Roles.CLIENT]:
            role = session.exec(select(Rol).where(Rol.name == role_name)).first()
            if not role:
                role = Rol(name=role_name, state=True)
                session.add(role)
        session.commit()

        # Crear usuario administrador si no existe
        admin_email = "admin@example.com"
        admin_user = session.exec(select(User).where(User.email == admin_email)).first()

        if not admin_user:
            admin_role = session.exec(select(Rol).where(Rol.name == Roles.ADMIN)).first()
            admin_user = User(
                email=admin_email,
                password=hash_password("admin123"),  # puedes cambiar la pass
                rol_id=admin_role.id,
            )
            session.add(admin_user)
            session.commit()


# Dependencia de sesión para inyectar en endpoints
session_dep = Annotated[Session, Depends(get_session)]
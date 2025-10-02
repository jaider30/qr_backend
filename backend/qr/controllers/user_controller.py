from fastapi import HTTPException, status, Depends
from sqlmodel import Session, select
from backend.qr.models.qrmodel import User, Rol, Roles
from backend.qr.schemas.qrschema import UserCreate, UserRead
from backend.security.auth import hash_password
from backend.qr.schemas.qrschema import Login, Token
from backend.qr.middleware.auth_middleware import create_access_token, verify_password
from backend.connectdata import get_session
from uuid import UUID
from backend.qr.schemas.qrschema import UserUpdate
from backend.qr.middleware.auth_middleware import get_current_user, get_password_hash


def register_user(user_data: UserCreate, session: Session) -> UserRead:
    # Validar contraseñas iguales
    if user_data.password != user_data.confirm_password:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Passwords do not match"
        )

    # Verificar si el email ya existe
    existing = session.exec(select(User).where(User.email == user_data.email)).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )

    # Asignar rol CLIENT por defecto
    client_role = session.exec(select(Rol).where(Rol.name == Roles.CLIENT)).first()
    if not client_role:
        raise HTTPException(status_code=500, detail="Role CLIENT not found")

    # Crear usuario
    new_user = User(
        email=user_data.email,
        password=hash_password(user_data.password),
        profile_picture=user_data.profile_picture,
        rol_id=client_role.id,
    )

    session.add(new_user)
    session.commit()
    session.refresh(new_user)

    return UserRead.model_validate(new_user)


def login_user(data: Login, session: Session = Depends(get_session)) -> Token:
    # Buscar usuario por email
    user = session.exec(select(User).where(User.email == data.email)).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales inválidas"
        )

    # Validar contraseña
    if not user.password or not verify_password(data.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales inválidas"
        )

    # Crear token
    access_token = create_access_token(data={"sub": str(user.id)})
    return Token(access_token=access_token)


def update_user(
    user_id: UUID,
    data: UserUpdate,
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_user),
) -> UserRead:
    user = session.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    # Permisos: solo Admin o el mismo usuario
    if current_user.rol.name != Roles.ADMIN and current_user.id != user_id:
        raise HTTPException(status_code=403, detail="No tienes permisos")

    # ✅ Validar correo único si el usuario quiere cambiarlo
    if data.email and data.email != user.email:
        existing_user = session.exec(select(User).where(User.email == data.email)).first()
        if existing_user:
            raise HTTPException(status_code=400, detail="El correo ya está registrado")
        user.email = data.email

    if data.profile_picture is not None:
        user.profile_picture = data.profile_picture

    if data.password is not None:
        user.password = get_password_hash(data.password)

    session.add(user)
    session.commit()
    session.refresh(user)
    return user

def get_users(
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_user),
) -> list[UserRead]:
    if current_user.rol.name != Roles.ADMIN:
        raise HTTPException(status_code=403, detail="No tienes permisos")

    users = session.exec(select(User)).all()
    return users


def get_user_id (
    user_id: UUID,
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_user),) -> UserRead:
    user = session.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    if current_user.rol.name != Roles.ADMIN and current_user.id != user_id:
        raise HTTPException(status_code=403, detail="No tienes permisos")

    return user
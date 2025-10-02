from __future__ import annotations
from typing import Optional
import re
from uuid import uuid4
from sqlmodel import Session, select
from backend.qr.models.qrmodel import User
from backend.security.auth import hash_password, verify_password

class UserService:
    def __init__(self, session: Session):
        self.session = session

    def get_by_username(self, username: str) -> Optional[User]:
        return self.session.exec(select(User).where(User.username == username)).first()

    def get_by_email(self, email: str) -> Optional[User]:
        return self.session.exec(select(User).where(User.email == email)).first()

    def create_user(self, username: Optional[str], email: str, password: str, rol_id: int = 1) -> User:
        if username:
            base_username = re.sub(r"[^a-zA-Z0-9_]+", "", username.lower()) or None
        else:
            base_username = None

        if base_username:
            # Ensure uniqueness if provided
            original = base_username
            counter = 1
            while self.get_by_username(base_username):
                counter += 1
                base_username = f"{original}{counter}"
        else:
            # Auto generate username from email local-part + short suffix
            local_part = email.split("@", 1)[0]
            local_part = re.sub(r"[^a-zA-Z0-9_]+", "", local_part.lower())[:12] or "user"
            suffix = uuid4().hex[:6]
            base_username = f"{local_part}_{suffix}"

        user = User(
            username=base_username,
            email=email,
            password=hash_password(password),
            rol_id=rol_id,
        )
        self.session.add(user)
        self.session.commit()
        self.session.refresh(user)
        return user

    def authenticate(self, username: str, password_plain: str) -> Optional[User]:
        user = self.get_by_username(username)
        if not user:
            return None
        if not verify_password(password_plain, user.password or ""):
            return None
        return user

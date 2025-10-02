"""Funciones de hashing de contraseñas usando pwdlib siguiendo la recomendación de FastAPI.

Instalación recomendada (elige uno de los backends):
    pip install "pwdlib[argon2]"

Uso:
    from backend.security.auth import hash_password, verify_password
    hashed = hash_password("mipassword")
    verify_password("mipassword", hashed)  # True
"""
from __future__ import annotations

from pwdlib import PasswordHash

# Crea un hasher recomendado (usa argon2 si está disponible, fallback seguro)
_pwd_hasher = PasswordHash.recommended()


def hash_password(password: str) -> str:
    return _pwd_hasher.hash(password)


def verify_password(password_plain: str, password_hash: str) -> bool:
    try:
        return _pwd_hasher.verify(password_plain, password_hash)
    except Exception:
        return False

__all__ = ["hash_password", "verify_password"]

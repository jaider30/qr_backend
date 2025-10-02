from fastapi import APIRouter, Depends
from sqlmodel import Session
from typing import List
from backend.qr.schemas.qrschema import UserCreate, UserRead, Login, Token
from backend.qr.controllers.user_controller import register_user, login_user, update_user, get_users, get_user_id
from backend.connectdata import get_session
from uuid import UUID
from backend.qr.schemas.qrschema import UserUpdate

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("/register", response_model=UserRead)
def register_user_(user: UserCreate, session: Session = Depends(get_session)):
    return register_user(user, session)

@router.post("/login", response_model=Token)
def login_user_(data: Login, result=Depends(login_user)):
    return result

@router.put("/{user_id}", response_model=UserRead)
def update_user_(user_id: UUID, data: UserUpdate, result=Depends(update_user)):
    
    return result

@router.get("/", response_model=list[UserRead])
def get_users_(result=Depends(get_users)):
    return result


@router.get("/{user_id}", response_model=UserRead)
def get_user_id_(user_id: UUID, result=Depends(get_user_id)):
    return result
from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import or_, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.security import *
from app.database.database import get_db
from app.models.user import User
from app.schemas.user import Token, UserCreate, UserResponse
from app.services.auth_limits import check_auth_limit

_dummy_password_hash = hash_password("not-a-real-account-password")

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/register", response_model=UserResponse, status_code=201)
def register(data: UserCreate, request: Request, db: Session = Depends(get_db)):
    check_auth_limit("register", request.client.host if request.client else "unknown")
    existing_user = db.scalar(
        select(User).where(
            or_(User.username == data.username, User.email == data.email)
        )
    )
    if existing_user:
        raise HTTPException(
            status_code=409,
            detail="Username or email already registered"
        )
    user = User(
        username=data.username,
        email=data.email,
        password_hash=hash_password(data.password)
    )
    db.add(user)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Username or email already registered"
        )
    db.refresh(user)
    return user

@router.post("/login", response_model=Token)
def login(
    request: Request,
    form: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    check_auth_limit("login", request.client.host if request.client else "unknown", form.username)
    user = db.scalar(
        select(User).where(User.username == form.username)
    )
    valid_password = verify_password(form.password, user.password_hash if user else _dummy_password_hash)
    if user is None or not valid_password:
        raise HTTPException(
            status_code=401,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"}
        )
    if not user.is_active:
        raise HTTPException(status_code=403, detail="Your account is blocked")
    return Token(access_token=create_access_token(user.id, user.token_version))

@router.get("/me", response_model=UserResponse)
def read_current_user(
    current_user: User = Depends(get_current_user)
):
    return current_user

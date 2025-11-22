from typing import Optional
from fastapi import Depends, HTTPException, APIRouter, status
from booking_app.db.database import SessionLocal
from booking_app.db.models import UserProfile, RefreshToken
from booking_app.db.schema import UserProfileSchema
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from jose import jwt
from fastapi.security import  (OAuth2PasswordBearer,
                               OAuth2PasswordRequestForm)
from booking_app.config import (ALGORITHM,SECRET_KEY,
                                ACCESS_TOKEN_LIFETIME,
                                REFRESH_TOKEN_LIFETIME)
from datetime import timedelta,datetime


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

auth_router = APIRouter(prefix='/auth', tags=['Auth'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def create_refresh_token(data:dict):
    return create_access_token(data, expires_delta=timedelta(days=REFRESH_TOKEN_LIFETIME))


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta if expires_delta else timedelta(minutes=ACCESS_TOKEN_LIFETIME) )
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


def verify_password(plain_password: str, hashed_password: str):
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str):
    return pwd_context.hash(password)


@auth_router.post('/register', response_model=dict)
async def register(user: UserProfileSchema, db: Session = Depends(get_db)):
    existing_user = db.query(UserProfile).filter(UserProfile.email == user.email).first()
    if existing_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered")

    hashed_password = get_password_hash(user.password)

    user_db = UserProfile(
        first_name=user.first_name,
        last_name=user.last_name,
        username=user.username,
        email=user.email,
        age=user.age,
        phone_number=user.phone_number,
        role=user.role,
        password=hashed_password,
    )

    db.add(user_db)
    db.commit()
    db.refresh(user_db)

    return {'message': 'User registered successfully ✅'}


from fastapi import Depends

@auth_router.post("/login")
async def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    user = db.query(UserProfile).filter(UserProfile.username == form_data.username).first()
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Маалымат туура эмес")

    access_token = create_access_token({"sub": user.username})
    refresh_token = create_refresh_token({"sub": user.username})

    new_token = RefreshToken(user_id=user.id, token=refresh_token)
    db.add(new_token)
    db.commit()

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }

@auth_router.post('/refresh')
async def refresh(refresh_token:str, db:Session=Depends(get_db)):
    stored_token=db.query(RefreshToken).filter(RefreshToken.token==refresh_token).first()
    if not stored_token:
        raise HTTPException(status_code=401, detail='маалымат туура эмес')

    access_token =create_access_token({'sub':stored_token.id})

    return {'access_token':access_token,'token_type':'bearer'}

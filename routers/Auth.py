from fastapi import  APIRouter, Depends, HTTPException
from pydantic import BaseModel
from models import User, Role
from database import SessionLocal
from sqlalchemy.orm import Session
from typing import Annotated
from passlib.context import CryptContext
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from datetime import datetime, timedelta
from jose import jwt, JWTError

pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")
SECRET_KEY = "1dd51a2f24c9a1d1b35a70546f9c1062fb36b1fb1a6258f2c8d73b3f87650a8f"
ALGORITHM = "HS256"
router = APIRouter(tags=["Authentication"])

class UserCreate(BaseModel):
    name: str
    email:str
    password: str
    is_active: bool
    role_id: int

class PasswordUpdate(BaseModel):
    password: str

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
db_dependency = Annotated[Session, Depends(get_db)]    

def authenticate_user(db, username: str, password: str):
    user = db.query(User).filter(User.name == username).first()
    if not user:
        return False
    if not pwd_context.verify(password, user.password):
        return False
    return user

def hash_password(password:str):
    return pwd_context.hash(password)

def create_token(username: str,user_id: int,role_id: int, expires_delta: timedelta):
    to_encode = {"sub": username, "user_id": user_id, "role_id": role_id}
    expire = datetime.utcnow() + expires_delta
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

def verify_token(token: Annotated[str, Depends(oauth2_scheme)]):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        user_id: int = payload.get("user_id")
        role_id: int = payload.get("role_id")
        if username is None or user_id is None or role_id is None:
            raise HTTPException(status_code=401, detail="Invalid token")
        return {"username": username, "user_id": user_id, "role_id": role_id}
    except jwt.JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")
user_dependency = Annotated[dict, Depends(verify_token)]        

@router.get("/users")
async def get_users(db: db_dependency, user: user_dependency):
    users = db.query(User).all()
    return users

@router.post("/users")
async def create_user(db: db_dependency, user: UserCreate):
    role = db.query(Role).filter(Role.id == user.role_id).first()
    if not role:
        raise HTTPException(status_code=404, detail="Role not found")

    new_user = User(
        name=user.name,
        email=user.email,
        password=hash_password(user.password),
        is_active=user.is_active,
        role_id=user.role_id
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user    

@router.post("/token")   
async def login_using_token(form_data: Annotated[OAuth2PasswordRequestForm, Depends()], db: db_dependency):
    user = authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(status_code=400, detail="Invalid credentials")
    access_token = create_token(user.name, user.id, user.role_id,timedelta(minutes=30))
    return {"access_token": access_token, "token_type": "bearer"}                        

@router.put("/users/{user_id}/password")
async def update_user_password(db: db_dependency, user_id: int, user: PasswordUpdate):
    update_user = db.query(User).filter(User.id == user_id).first()
    if not update_user:
        raise HTTPException(status_code=404, detail="User not found")
    update_user.password = hash_password(user.password)
    db.commit()
    db.refresh(update_user)
    return update_user

@router.get("/users/{user_id}")
async def get_user(db: db_dependency, current_user: user_dependency):
    user = db.query(User).filter(User.id == current_user.get("user_id")).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.put("/users/{user_id}")
async def update_user_phone_number(phone_number: str, db: db_dependency, current_user: user_dependency):
    user = db.query(User).filter(User.id == current_user.get("user_id")).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    user.phone_number = phone_number
    db.commit()
    db.refresh(user)
    return user
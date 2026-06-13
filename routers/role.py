from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from typing import Optional, Annotated
from database import SessionLocal
from models import Role, User, Items
from sqlalchemy.orm import Session
from .Auth import verify_token

router = APIRouter(tags=["Roles"])
user_dependency = Annotated[dict, Depends(verify_token)]


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
db_dependency = Annotated[Session, Depends(get_db)]

@router.get("/roles")
async def get_roles(db: db_dependency):
    get_roles = db.query(Role).all()
    return get_roles

@router.get("/roles/{role_id}")
async def get_role(role_id: int, db: db_dependency):
    role = db.query(Role).filter(Role.id == role_id).first()
    if not role:
        raise HTTPException(status_code=404, detail="Role not found")
    return role

@router.get("/roles/{role_id}/users")
async def get_users_by_role(role_id: int, db: db_dependency, user: user_dependency):
    if user.get("role_id") != role_id:
        raise HTTPException(status_code=403, detail="Role does not match authenticated user")
    users = db.query(User).filter(User.role_id == role_id).all()
    if not users:
        raise HTTPException(status_code=404, detail="No users found for this role")
    return users

@router.delete("/roles/{role_id}")
async def delete_user_items_by_role(role_id: int, db: db_dependency, user: user_dependency):
    if user.get("role_id") != role_id:
        raise HTTPException(status_code=403, detail="Role does not match authenticated user")

    current_user = db.query(User).filter(
        User.id == user.get("user_id"),
        User.role_id == role_id,
        User.name == user.get("username")
    ).first()

    if not current_user:
        raise HTTPException(status_code=404, detail="Authenticated user not found for this role")

    deleted_items = db.query(Items).filter(Items.user_id == current_user.id).all()
    if not deleted_items:
        raise HTTPException(status_code=404, detail="No items found for this user")

    for item in deleted_items:
        db.delete(item)

    db.commit()
    return f"Deleted {len(deleted_items)} item(s) for user {current_user.name} with role id {role_id}"
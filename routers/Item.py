from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from typing import Optional, Annotated
from database import SessionLocal
from models import Items
from sqlalchemy.orm import Session
from .Auth import verify_token

router = APIRouter(tags=["Items"])



class Item(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    description: Optional[str] = None
    price: float = Field(gt=0)
    quantity: int = Field(gt=0)
    Location: str = Field(default="Unknown")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependency = Annotated[Session, Depends(get_db)]
user_dependency = Annotated[dict, Depends(verify_token)]

@router.get("/items")
async def get_items(db: db_dependency):
    get_items = db.query(Items).all()
    return get_items

@router.get("/items/{item_id}")
async def get_item(user: user_dependency, db: db_dependency, item_id: int):
    get_item = db.query(Items).filter(Items.id == item_id)\
    .filter(Items.user_id == user.get("user_id")).first()
    if not get_item:
        raise HTTPException(status_code=404, detail="Item not found")
    return get_item

@router.post("/items")
async def create_item(user: user_dependency, db: db_dependency, item: Item):
    if not user:
        raise HTTPException(status_code=401, detail="Unauthorized")
    new_item = Items(
        name=item.name,
        description=item.description,
        price=item.price,
        quantity=item.quantity,
        Location=item.Location,
        user_id = user.get("user_id")
    )
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    return new_item

@router.put("/items/{item_id}")
async def update_item(user: user_dependency, db: db_dependency, item_id: int, item: Item):
    if not user:
        raise HTTPException(status_code=401, detail="Unauthorized")
    update_item = db.query(Items).filter(Items.id == item_id)\
    .filter(Items.user_id == user.get("user_id")).first()
    if not update_item:
        raise HTTPException(status_code=404, detail="Item not found")
    update_item.name = item.name
    update_item.description = item.description
    update_item.price = item.price
    update_item.quantity = item.quantity
    update_item.Location = item.Location
    db.commit()
    db.refresh(update_item)
    return update_item

@router.delete("/items/{item_id}")
async def delete_item(user: user_dependency, db:db_dependency, item_id: int):
    if not user:
        raise HTTPException(status_code=401, detail="Unauthorized")
    delete_item = db.query(Items).filter(Items.id == item_id)\
    .filter(Items.user_id == user.get("user_id")).first()
    if not delete_item:
        raise HTTPException(status_code=404, detail="Item not found")
    db.delete(delete_item)
    db.commit()
    return f"Item with id {item_id} has been deleted, {delete_item.name} successfully"
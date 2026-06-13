# from fastapi import FastAPI

# app = FastAPI()


# print("🔥 THIS FILE IS RUNNING 🔥")

# @app.get("/")
# def home():
#     return {"message": "Server is working"}

# @app.get("/hello")
# def hello():
#     return {"msg": "HELLO UPDATED"}

# from fastapi import FastAPI,status,HTTPException
# from pydantic import BaseModel

# app = FastAPI()
# class Item(BaseModel):
#     name:str

# @app.get("/Items/",response_model=Item)    
# def get_item():
#     return {"name":"mani","password":"1234"}

# from typing import List

# @app.get("/users", response_model=List[Item])
# def get_users():
#     return [
#         {"name": "Mani"},
#         {"name": "Ravi"}
#     ]

# from typing import Optional

# class User(BaseModel):
#     name: str
#     age: Optional[int] = None

# Code	Meaning
# 200	Success
# 201	Created
# 400	Bad request
# 404	Not found
# 422	Validation error
# 500	Server error

# from fastapi import status,Depends

# @app.post("/create", status_code=status.HTTP_201_CREATED)
# def create():
#     return {"msg": "Created"}

# from fastapi import HTTPException

# @app.get("/items/{id}")
# def get_item(id: int):
#     if id != 1:
#         raise HTTPException(status_code=404, detail="Item not found")
#     return {"id": id}

# from fastapi import FastAPI, HTTPException, status
# from pydantic import BaseModel

# app = FastAPI()

# class Item(BaseModel):
#     name: str
#     price: float

# @app.post("/items", response_model=Item, status_code=201)
# def create_item(item: Item):
#     if item.price <= 0:
#         raise HTTPException(status_code=400, detail="Invalid price")
#     return item



# app = FastAPI()

# def common_function():
#     return "Hello from dependency"

# @app.get("/")
# def home(data = Depends(common_function)):
#     return {"message": data}

# from sqlalchemy import create_engine
# from sqlalchemy.orm import sessionmaker


# DATABASE_URL = "postgresql://postgres:6544@localhost/testdb"

# engine = create_engine(DATABASE_URL)

# SessionLocal = sessionmaker(bind=engine)

# # models.py
# from sqlalchemy.orm import declarative_base
# from sqlalchemy import Column, Integer, String
# from sqlalchemy.orm import Session

# Base = declarative_base()

# class ItemDB(Base):
#     __tablename__ = "items"

#     id = Column(Integer, primary_key=True, index=True)
#     name = Column(String)


# app = FastAPI()

# # # Create tables
# Base.metadata.create_all(bind=engine)

# # Dependency (DB connection)
# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()

# # Create item
# @app.post("/items")
# def create_item(name: str, db: Session = Depends(get_db)):
#     item = ItemDB(name=name)
#     db.add(item)
#     db.commit()
#     db.refresh(item)
#     return item

# # Get items
# @app.get("/items")
# def get_items(db: Session = Depends(get_db)):
#     return db.query(ItemDB).all()

# from fastapi import HTTPException

# # get one item
# @app.get("/items/{item_id}")
# def get_item(item_id: int, db: Session = Depends(get_db)):
#     item = db.query(ItemDB).filter(ItemDB.id == item_id).first()
    
#     if not item:
#         raise HTTPException(status_code=404, detail="Item not found")
    
#     return item

# # update
# @app.put("/items/{item_id}")
# def update_item(item_id: int, name: str, db: Session = Depends(get_db)):
#     item = db.query(ItemDB).filter(ItemDB.id == item_id).first()

#     if not item:
#         raise HTTPException(status_code=404, detail="Item not found")

#     item.name = name
#     db.commit()
#     db.refresh(item)

#     return item

# # delete
# @app.delete("/items/{item_id}")
# def delete_item(item_id: int, db: Session = Depends(get_db)):
#     item = db.query(ItemDB).filter(ItemDB.id == item_id).first()

#     if not item:
#         raise HTTPException(status_code=404, detail="Item not found")

#     db.delete(item)
#     db.commit()

#     return {"message": "Deleted successfully"}

# from sqlalchemy import create_engine
# from sqlalchemy.orm import sessionmaker
# from pydantic import BaseModel
# from sqlalchemy.orm import declarative_base
# from sqlalchemy import Column,Integer,String

# DATABASE_URL = "postgresql://postgres:6544@localhost/testdb"
# engine = create_engine(DATABASE_URL)
# sessionlocal = sessionmaker(bind=engine)


# class Item(BaseModel):
#     name: str
#     id: int

# Base = declarative_base()
# class ItemDB(Base):
#     __tablename__ = "items"

#     id = Column(Integer, primary_key=True, index=True)
#     name = Column(String)

# Base.metadata.create_all(bind=engine)

# from fastapi import FastAPI,Depends,HTTPException
# from sqlalchemy.orm import Session

# app = FastAPI()

# def get_db():
#     db = sessionlocal()
#     try:
#         yield db
#     finally:
#         db.close()

# @app.post("/items")
# def create_item(item:Item, db: Session = Depends(get_db)):
#     new_item = ItemDB(name=item.name)
#     db.add(new_item)
#     db.commit()
#     db.refresh(new_item)
#     return new_item

# @app.get("/items")
# def get_items(item:Item,db: Session = Depends(get_db)):
#     item = db.query(ItemDB).filter(ItemDB.id == item.id).first()
#     if not item:
#         raise HTTPException(status_code=404,detail = "Item not found")
#     return item

# @app.get("/items")
# def get_all(db: Session = Depends(get_db)):
#     return db.query(ItemDB).all()

# @app.delete("/items/{item_id}")
# def delete_item(item_id: int,db: Session = Depends(get_db)):
#     item = db.query(ItemDB).filter(ItemDB.id == item_id).first()
#     if not item:
#         raise HTTPException(status_code=404, detail="Item not found")
#     db.delete(item)
#     db.commit()
#     return {"message": "Deleted successsfully"}

# @app.delete("items")
# def delete_all(db: Session = Depends(get_db)):
#     db.query(ItemDB).delete()
#     db.commit()
#     return {"message": "All items deleted successfully"}

# @app.delete("/reset")
# def reset_table(db: Session = Depends(get_db)):
#     db.execute("TRUNCATE TABLE items RESTART IDENTITY")
#     db.commit()
    
#     return {"message": "Reset done"}

#JWT Authentication
         # Hash Password
# from passlib.context import CryptContext
# from fastapi.security import OAuth2PasswordBearer

# pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")

# def hash_password(password: str):
#     return pwd_context.hash(password)

# def verify_password(plain, hashed):
#     return pwd_context.verify(plain, hashed)

             # Register User
# @app.post("/register")
# def register(user: User, db: Session = Depends(get_db)):
#     hashed = hash_password(user.password)

#     new_user = ItemDB(
#         name=user.name,
#         age=user.age,
#         email=user.email,
#         password=hashed
#     )

#     db.add(new_user)
#     db.commit()

#     return {"message": "User created"}

        #    Create JWT Token
# from jose import jwt
# from datetime import datetime, timedelta

# SECRET_KEY = "mysecret"
# ALGORITHM = "HS256"

# def create_token(data: dict):
#     to_encode = data.copy()
#     expire = datetime.utcnow() + timedelta(minutes=2)
#     to_encode.update({"exp": expire})
#     return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


               #Login api
# @app.post("/login")
# def login(email: str, password: str, db: Session = Depends(get_db)):
#     user = db.query(ItemDB).filter(ItemDB.email == email).first()

#     if not user or not verify_password(password, user.password):
#         return {"error": "Invalid credentials"}

#     token = create_token({"sub": user.email})

#     return {"access_token": token}

# oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

# def get_current_user(token: str = Depends(oauth2_scheme)):
#     try:
#         payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
#         return payload["sub"]
#     except:
#         raise HTTPException(401, "Invalid token")
# HEADER + PAYLOAD + SECRET_KEY → SIGNATURE

# @app.get("/protected")
# def protected(user: str = Depends(get_current_user)):
#     return {"message": f"Hello {user}"}

# from fastapi import FastAPI, HTTPException, Depends
# from database import User,get_db,ItemDB
# from sqlalchemy.orm import Session

# app = FastAPI()

# @app.post("/users")
# def create_user(user: User, db: Session = Depends(get_db)):
#     new_user = ItemDB(name = user.name, email = user.email, age = user.age)
#     db.add(new_user)
#     db.commit()
#     db.refresh(new_user)
#     return new_user

# @app.get("/users")
# def get_users(db: Session = Depends(get_db)):
#     return db.query(ItemDB).all()

# @app.put("/users/{user_id}")
# def update_user(user_id: int, user: User, db: Session = Depends(get_db)):
#     current_user = db.query(ItemDB).filter(ItemDB.id == user_id).first()
#     if not current_user:
#         raise HTTPException(status_code=404, detail="User not found")
#     current_user.name = user.name
#     current_user.email = user.email
#     db.commit()
#     db.refresh(current_user)
#     return current_user

# limit + offest
# @app.get("/users")
# def get_users(page: int = 1, limit: int = 5, db: Session = Depends(get_db)):
#     return db.query(User)\
#              .limit(limit)\
#              .offset((page - 1) * limit)\
#              .all()

# Jwt Authentication
# from fastapi import FastAPI,Depends,HTTPException
# from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
# from sqlalchemy.orm import Session
# from datetime import datetime,timedelta
# from jose import jwt,JWTError
# from passlib.context import CryptContext

# SECRETE_KEY = "mysecrete"
# ALGORITHM = "HS256"
# TIME = 30

# app = FastAPI()
# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
# print(pwd_context.hash("1234"))

# def hash_password(password: str):
#         return pwd_context.hash(password[:72])

# def verify_password(plain, hashed):
#     return pwd_context.verify(plain[:72], hashed)     

# Outh =  OAuth2PasswordBearer(tokenUrl="login")

# fake_user = {
#     "username": "mani",
#     "password": "$2b$12$l0X3k03./ffRG6OwCPxs/OfT/lTmp06gs6VlQigokbud7gqkhUH.6"
# }
# def create_token(data: dict):
#         to_encode = data.copy()
#         expire = datetime.utcnow() + timedelta(TIME)
#         to_encode.update({"exp":expire})
#         return jwt.encode(to_encode,SECRETE_KEY,algorithm=ALGORITHM)

# @app.post("/login")
# def login(form_data: OAuth2PasswordRequestForm = Depends()):
#         if form_data.username != fake_user["username"]:
#             raise HTTPException(status_code=400, detail="User not found")

#         if not verify_password(form_data.password, fake_user["password"]):
#             raise HTTPException(status_code=400, detail="Wrong password")

#         token = create_token({"sub": form_data.username})

#         return {
#             "access_token": "token",
#             "token_type": "bearer"
#         }

# def get_current_user(token: str = Depends(Outh)):
#     try:
#         payload = jwt.decode(token, SECRETE_KEY, algorithms=[ALGORITHM])
#         return payload["sub"]
#     except JWTError:
#         raise HTTPException(status_code=401, detail="Invalid token")


# @app.get("/protected")
# def protected(user: str = Depends(get_current_user)):
#     return {"message": f"Hello {user}"}

# from fastapi import FastAPI,HTTPException,Depends
# from pydantic import BaseModel
# from sqlalchemy.orm import Session,declarative_base,sessionmaker
# from sqlalchemy import Column,Integer,String,create_engine
# from jose import jwt,JWTError
# from passlib.context import CryptContext
# from datetime import datetime,timedelta
# from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm

# DATABASE_URL = "postgresql://postgres:6544@localhost/testdb"
# engine = create_engine(DATABASE_URL)
# SessionLocal = sessionmaker(bind=engine)
# Base = declarative_base()
# app = FastAPI()

# class UserCreate(BaseModel):
#     username:str
#     password:str
#     role: str="user"

# class UserDB(Base):
#     __tablename__ = "usersData"

#     id = Column(Integer, primary_key=True, index=True)
#     username = Column(String, unique=True, index=True)
#     password = Column(String)
#     role = Column(String, default="user")

# Base.metadata.create_all(bind=engine)
# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()

# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
# SECRETE_KEY = "mysecrete"
# ALGORITHM = "HS256"
# def hash_password(password: str):
#     return pwd_context.hash(password[:72])
# def verify_password(plain, hashed):
#     return pwd_context.verify(plain[:72], hashed)

# @app.post("/register")
# def create_user(user:UserCreate, db: Session = Depends(get_db)):
#     existing = db.query(UserDB).filter(UserDB.username == user.username).first()
#     if existing:
#         raise HTTPException(status_code=400, detail="User already exists")

#     hashed_password = hash_password(user.password)
#     new_user = UserDB(username=user.username, password=hashed_password, role=user.role)
#     db.add(new_user)
#     db.commit()
#     db.refresh(new_user)
#     return new_user

# def create_token(data: dict):
#     to_encode = data.copy()
#     expire = datetime.utcnow() + timedelta(minutes=30)
#     to_encode.update({"exp": expire})
#     return jwt.encode(to_encode, SECRETE_KEY, algorithm=ALGORITHM)

# @app.post("/login")
# def login_user(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
#     user = db.query(UserDB).filter(UserDB.username == form_data.username).first()
#     if not user or not verify_password(form_data.password, user.password):
#         raise HTTPException(status_code=400, detail="Invalid credentials")
    
#     token = create_token({"sub": user.username, "role": user.role})
#     return {"access_token": token, "token_type": "bearer"}

# def get_current_user(token: str = Depends(OAuth2PasswordBearer(tokenUrl="login"))):
#     try:
#         payload = jwt.decode(token, SECRETE_KEY, algorithms=[ALGORITHM])
#         return payload
#     except JWTError:
#         raise HTTPException(status_code=401, detail="Invalid token")
    
# def require_role(required_role: str):
#     def role_checker(user: dict = Depends(get_current_user)):
#         if user["role"] != required_role:
#             raise HTTPException(status_code=403, detail="Forbidden")
#         return user
#     return role_checker

# @app.get("/user")
# def protected_user(user: dict = Depends(require_role("user"))):
#     return {"message": f"Hello {user['sub']}! You have user access."}

# @app.delete("/admin")
# def protected_admin(user: dict = Depends(require_role("admin"))):
#     return {"message":"Data deleted successfully! by admin"}    

# -------------------------------------------------------------------- Udemy FastAPI Course --------------------------------------------------------------------

# Books = [
#     {"id": 1, "title": "Book One", "author": "Author A"},
#     {"id": 2, "title": "Book Two", "author": "Author B"},
#     {"id": 3, "title": "Book Three", "author": "Author C"},
#     {"id": 4, "title": "Book Four", "author": "Author D"},
#     {"id": 5, "title": "Book Five", "author": "Author E"},
#     {"id": 6, "title": "Book Six", "author": "Author F"}
# ]

# from fastapi import FastAPI, HTTPException, Query
# from pydantic import BaseModel

# class Book(BaseModel):
#     id: int
#     title:str
#     author:str

# app = FastAPI()

# @app.get("/books")
# async def get_books(book_id: int = Query(gt = 0, lt = 10)):
#     for book in Books:
#         if book.get("id") == book_id:
#             return book
#     raise HTTPException(status_code=404, detail="Book not found")

# @app.put("/books/update_book/{book_id}")
# async def update_book(book_id: int, book: Book):
#     for i in range (len(Books)):
#         if Books[i].get("id") == book_id:
#             Books[i]["title"] = book.title
#             Books[i]["author"] = book.author
#             return Books[i]
#     raise HTTPException(status_code=404, detail="Book not found")

# @app.delete("/books/delete_book/{book_id}")
# async def delete_book(book_id: int):
#     for i in range (len(Books)):
#         if Books[i].get("id") == book_id:
#             Books.pop(i)
#             return {"message": "Book deleted successfully"}
#     raise HTTPException(status_code=404, detail="Book not found")

# @app.post("/books/add_book")
# async def add_book(book: Book):
#     Books.append(book.dict())
#     return book

# from fastapi import FastAPI, HTTPException, Depends, Path
# from sqlalchemy.orm import Session
# from typing import Annotated
# from database import engine, Base, SessionLocal
# import models
# from models import Todo
# from pydantic import BaseModel, Field

# app = FastAPI()
# models.Base.metadata.create_all(bind=engine)

# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()

# db_dependency = Annotated[Session, Depends(get_db)]

# class TodoCreate(BaseModel):
#     title: str = Field(min_length=1, max_length=255)
#     description: str = Field(default=None, max_length=255)
#     completed: bool = Field(default=False)
#     priority: int = Field(gt=0, lt=6)


# @app.get("/todos")
# def get_todos(db: db_dependency):
#     todos = db.query(Todo).all()
#     return todos

# @app.get("/todos/{todo_id}")
# async def get_todo(db: db_dependency, todo_id: int = Path(gt=0)):
#     todo = db.query(Todo).filter(Todo.id == todo_id).first()
#     if not todo:
#         raise HTTPException(status_code=404, detail="Todo not found")
#     return todo

# @app.post("/todos")
# async def create_todo(db: db_dependency, todo: TodoCreate):
#     new_todo = Todo(
#         title=todo.title,
#         description=todo.description,
#         completed=todo.completed,
#         priority=todo.priority,
#     )
#     db.add(new_todo)
#     db.commit()
#     db.refresh(new_todo)
#     return new_todo

# @app.put("/todos/{todo_id}")
# async def update_todo(db: db_dependency, todo_id: int, todo:TodoCreate = None):
#     update_todo = db.query(Todo).filter(Todo.id == todo_id).first()
#     if not update_todo:
#         raise HTTPException(status_code = 404, detail="Todo not found")
#     update_todo.title = todo.title
#     update_todo.description = todo.description
#     update_todo.completed = todo.completed
#     update_todo.priority = todo.priority
#     db.commit()
#     db.refresh(update_todo)
#     return update_todo

# @app.delete("/todos/{todo_id}")
# async def delete_todo(db: db_dependency, todo_id: int):
#     delete_todo = db.query(Todo).filter(Todo.id == todo_id).first()
#     if not delete_todo:
#         raise HTTPException(status_code=404, detail="Todo not found")
#     db.delete(delete_todo)
#     db.commit()
#     return f"Todo with id {todo_id} deleted successfully, {delete_todo.title}!"

#------------------------------------------------------------------- Authentication and Authorization -------------------------------------------------------------------
import models
from fastapi import FastAPI
from database import engine, Base
from routers import Auth, Item, role

app = FastAPI(title="Item API with Authentication")
models.Base.metadata.create_all(bind=engine)

@app.get("/health")
def health_check():
    return {"status": "ok"}

app.include_router(Auth.router)
app.include_router(Item.router)
app.include_router(role.router)
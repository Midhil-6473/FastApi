# from sqlalchemy import create_engine,Column,Integer,String
# from sqlalchemy.orm import sessionmaker, declarative_base
# from pydantic import BaseModel

# DATABASE_URL = "mysql+pymysql://root:Midhil%402007@localhost:3306/data"

# engine = create_engine(DATABASE_URL)
# SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
# Base = declarative_base()

# class ItemDB(Base):
#     __tablename__ = "items"
#     id = Column(Integer, primary_key=True, index=True)
#     name = Column(String(255), index=True)
#     age = Column(Integer)
#     email = Column(String(255), unique=True, index=True)

# class Item(BaseModel):
#     name: str
#     age: int
#     email: str

# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()

# Base.metadata.create_all(bind=engine)

# joins
# class User(Base):
#     __tablename__ = "users"
#     id = Column(Integer, primary_key=True)
#     name = Column(String)

# class Post(Base):
#     __tablename__ = "posts"
#     id = Column(Integer, primary_key=True)
#     title = Column(String)
#     user_id = Column(Integer, ForeignKey("users.id"))

# db.query(User.name, Post.title)\
#   .join(Post, User.id == Post.user_id)\
#   .all()

# db.query(User.name, Post.title)\
#   .outerjoin(Post, User.id == Post.user_id)\
#   .all()

#Raw SQL queries
# result = db.execute("SELECT * FROM users").fetchall()

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String
import os
from pathlib import Path

DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
	env_file = Path(__file__).with_name(".env")
	if env_file.exists():
		for line in env_file.read_text(encoding="utf-8").splitlines():
			if line.startswith("DATABASE_URL="):
				DATABASE_URL = line.split("=", 1)[1].strip().strip('"').strip("'")
				break

if not DATABASE_URL:
	raise RuntimeError("DATABASE_URL is not set")
os.environ["DATABASE_URL"] = DATABASE_URL

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

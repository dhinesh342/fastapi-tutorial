from fastapi import FastAPI,Depends,status,Response,HTTPException
from fastapi.middleware.cors import CORSMiddleware
# from typing import List
# from sqlalchemy.orm import Session
from . import models
from .database import engine,get_db
# from .hashing import Hash
from .routers import blog,user,authentication

app=FastAPI()

models.Base.metadata.create_all(engine)

origins=[
    "http://localhost:5173",
    "http://localhost",
    "http://127.0.0.1:5173"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
     allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# def get_db():
#     db=SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()

app.include_router(authentication.router)
app.include_router(blog.router)
app.include_router(user.router)



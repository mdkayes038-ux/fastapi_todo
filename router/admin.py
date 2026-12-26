from fastapi import FastAPI,APIRouter,HTTPException
from database import SessionLocal
from fastapi import Depends
from datetime import timedelta,timezone,datetime
from sqlalchemy.orm import Session
from typing import Annotated,Optional
from pydantic import BaseModel
from models import todos
from models import user
from passlib.context import CryptContext
from fastapi.security import OAuth2PasswordRequestForm,OAuth2PasswordBearer
from router.auth import decode_user
from jose import jwt

router = APIRouter()

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_depend=Annotated[Session,Depends(get_db)]
user_depend=Annotated[dict,Depends(decode_user)]

@router.get("/admin/todo")
def view(db:db_depend,user:user_depend):
    if user is None or user.get('role') != 'admin' :
        raise HTTPException(status_code=401,detail="no user found")
    return db.query(todos).all()

@router.delete("/admin/delete/{id}")
def update_todo(db:db_depend,user:user_depend,id:int):
    if user is None or user.get('role')!='admin':
         raise HTTPException(status_code=401,detail="no user found")

    todo= db.query(todos).filter(todos.id == id).first()

    if todo is None:
        raise HTTPException(status_code=404,detail="id de mc")

    db.query(todos).filter(todos.id == id).delete()

    db.commit()
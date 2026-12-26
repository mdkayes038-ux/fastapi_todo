from fastapi import FastAPI,HTTPException
import models
from pydantic import BaseModel, Field
from database import engine,SessionLocal
from fastapi import Depends
from models import todos,user
from database import SessionLocal
from typing import Annotated,Optional
from sqlalchemy.orm import Session
from router import auth,admin
from router.auth import decode_user

class TodoCreate(BaseModel):
        id:int
        title:str
        discription:str=Field(max_length=100)
        priority:int=Field(gt=0,lt=6)
        completed:bool

class updatetodo(BaseModel):
        title:Optional[str]=Field(default=None )
        discription:Optional[str]=Field(default=None ,max_length=100)
        priority:Optional[int]=Field(gt=0,lt=6)
        completed:Optional[bool]=Field(default=None )

app = FastAPI()

models.Base.metadata.create_all(bind=engine)
app.include_router(auth.router)
app.include_router(admin.router)

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_depend=Annotated[Session,Depends(get_db)]
user_depend=Annotated[dict,Depends(decode_user)]

@app.get("/")
def view(db:db_depend,user:user_depend):

    if user is None:
        raise HTTPException(status_code=401,detail="no user found")
    
    return db.query(todos).filter(todos.owner_id == user.get('id')).all()

@app.get("/todos/{id}")
def view_id(db:db_depend,user:user_depend,id:int):

    if user is None:
         raise HTTPException(status_code=401,detail="no user found")
    
    todo= db.query(todos).filter(todos.owner_id == user.get('id')).filter(todos.id == id).first()

    if todo is not None:
        return todo
    else:
        raise HTTPException(status_code=404,detail="id de mc")

@app.post("/create")
def add_todo(db:db_depend,user:user_depend,new_todo:TodoCreate):
     if user is None:
          raise HTTPException(status_code=401,detail="no user found")
     
     todo_model=todos(**new_todo.model_dump(),owner_id=user.get('id'))
     db.add(todo_model)
     db.commit()


@app.put("/edit/{id}")
def update_todo(db:db_depend,user:user_depend,id:int,todo_update:updatetodo):
    if user is None:
         raise HTTPException(status_code=401,detail="no user found")
    
    todo= db.query(todos).filter(todos.owner_id == user.get('id')).filter(todos.id == id).first()

    if todo is None:
        raise HTTPException(status_code=404,detail="id de mc")
    
    update_data=todo_update.model_dump(exclude_unset=True)

    for key,valu in update_data.items():
         setattr(todo,key,valu) #todo.key=valu

    db.commit()

@app.delete("/delete/{id}")
def update_todo(db:db_depend,user:user_depend,id:int):
    if user is None:
         raise HTTPException(status_code=401,detail="no user found")

    todo= db.query(todos).filter(todos.owner_id == user.get('id')).filter(todos.id == id).first()

    if todo is None:
        raise HTTPException(status_code=404,detail="id de mc")

    db.query(todos).filter(todos.owner_id == user.get('id')).filter(todos.id == id).delete()

    db.commit()


@app.get("/user")
def get_user(db:db_depend,user_s:user_depend):

    if user is None:
        raise HTTPException(status_code=401,detail="no user found")
    
    return db.query(user).filter(user.id == user_s.get('id')).first()
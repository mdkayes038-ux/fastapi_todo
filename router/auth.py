from fastapi import FastAPI,APIRouter,HTTPException
from database import SessionLocal
from fastapi import Depends
from datetime import timedelta,timezone,datetime
from sqlalchemy.orm import Session
from typing import Annotated,Optional
from pydantic import BaseModel,Field
from models import user
from passlib.context import CryptContext
from fastapi.security import OAuth2PasswordRequestForm,OAuth2PasswordBearer
from jose import jwt,JWTError

router = APIRouter()

bcrypt_context= CryptContext(schemes=['bcrypt'],deprecated="auto")
OAuth_bearer=OAuth2PasswordBearer(tokenUrl='login')

SECRET_KEY='af8844d63d2d9996ed3e464c556f71a44ab2e5ab37779ff258cd5d328b399fd6'
ALGORITHOM='HS256'

class user_add(BaseModel):
        
         email:str
         username:str
         fastname:str
         lastname:str
         password:str
         role:str
         phone_number:str

class updateuser(BaseModel):
        email:Optional[str]=Field(default=None )
        username:Optional[str]=Field(default=None)
        fastname:Optional[str]=Field(default=None)
        lastname:Optional[str]=Field(default=None)
        phone_number:Optional[str]=Field(default=None)


class updatepassword(BaseModel):
     current_password:str
     new_password:str

def check_user(username,password,db):
     user_c=db.query(user).filter(user.username == username).first()

     if user_c is None:
          return False
     if bcrypt_context.verify(password,user_c.hash_password):
          return user_c
     return False

def create_token(username:str,user_id:int,role:str,exp_delta:timedelta):
     encode={"sub":username,"id":user_id,"role":role}
     expir=datetime.now(timezone.utc) + exp_delta
     encode.update({'exp':expir})
     return jwt.encode(encode,SECRET_KEY,algorithm=ALGORITHOM)



def decode_user(token: Annotated[str, Depends(OAuth_bearer)]):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHOM])
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid or expired token")

    username = payload.get("sub")
    user_id = payload.get("id")
    role = payload.get("role")
    if username is None or user_id is None:
        raise HTTPException(status_code=401, detail="Invalid token payload")
    return {"username": username, "id": user_id, "role": role}

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_depend=Annotated[Session,Depends(get_db)]
user_depend=Annotated[dict,Depends(decode_user)]

@router.post("/createuser")
def add_user(db:db_depend,new_user:user_add):
     user_model=user(
            
                email= new_user.email,
                username= new_user.username,
                fastname= new_user.fastname,
                lastname= new_user.lastname,
                hash_password=bcrypt_context.hash( new_user.password),
                is_active= True,
                role= new_user.role,
                phone_number=new_user.phone_number
     )

     db.add(user_model)
     db.commit()


@router.post("/login")
def user_login(db:db_depend,form_data:Annotated[OAuth2PasswordRequestForm,Depends()]):
     
     user_c=check_user(form_data.username,form_data.password,db)
     if not user_c:
          return "authtication failed"

     token=create_token(user_c.username,user_c.id,user_c.role,timedelta(minutes=40))

     return {'access_token':token,'token_type':'bearer'}


@router.put("/edit_user")
def update_todo(db:db_depend,user_c:user_depend,user_update:updateuser):
    if user is None:
         raise HTTPException(status_code=401,detail="no user found")
    
    usera= db.query(user).filter(user.id == user_c.get('id')).first()

    
    update_data=user_update.model_dump(exclude_unset=True)

    for key,valu in update_data.items():
         setattr(usera,key,valu) #todo.key=valu

    db.commit()

@router.put("/passwordupdate")
def update_password(db:db_depend,user_c:user_depend,password_update:updatepassword):
    if user is None:
         raise HTTPException(status_code=401,detail="no user found")
    
    usera= db.query(user).filter(user.id == user_c.get('id')).first()

    if not bcrypt_context.verify(password_update.current_password,usera.hash_password):
         raise HTTPException(status_code=401,detail="mc")

    usera.hash_password=bcrypt_context.hash(password_update.new_password)

    db.add(usera)
    db.commit()
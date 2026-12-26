from database import Base
from sqlalchemy import Column,Integer, String, Boolean,ForeignKey

class todos(Base):
    __tablename__='todos'

    id=Column(Integer,primary_key=True)
    title=Column(String)
    discription=Column(String)
    priority=Column(Integer)
    completed=Column(Boolean,default=False)
    owner_id=Column(Integer,ForeignKey("users.id"))


class user(Base):
    __tablename__='users'

    id=Column(Integer,primary_key=True,index=True)
    email=Column(String,unique=True)
    username=Column(String,unique=True)
    fastname=Column(String)
    lastname=Column(String)
    hash_password=Column(String)
    is_active=Column(Boolean,default=False)
    role=Column(String)
    phone_number=Column(String)
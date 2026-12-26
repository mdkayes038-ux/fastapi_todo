from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

SQLALCHEMY_DATABASE_URL = 'postgresql://postgres.pvrqjsbgdprpzupwvtyv:md01kayes01@aws-0-eu-west-3.pooler.supabase.com:5432/postgres'
#SQLALCHEMY_DATABASE_URL = "sqlite:///./todos.db"
#SQLALCHEMY_DATABASE_URL = 'postgresql://postgres:password@localhost/todosaplicationdatabase'
#SQLALCHEMY_DATABASE_URL = 'postgresql+psycopg2://postgres:password@localhost/todosaplicationdatabase'
#SQLALCHEMY_DATABASE_URL = 'mysql+pymysql://root:password@127.0.0.1:3306/todosaplicationdatabase'

engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()
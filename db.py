from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

DATABASE_URL = "postgresql+psycopg2://demo_xsli_user:a1PEs122j2Z1GeiiN2aO0YgjjVv66hxH@dpg-dc4nvbmc6qcc73eb1pig-a.oregon-postgres.render.com/demo_xsli"

engine = create_engine(DATABASE_URL)
session_local = sessionmaker(autocommit = False, autoflush= False, bind=engine)
base = declarative_base()


# def get_connection():
#     db = session_local()
#     try:
#         yield db
#     finally:
#         db.close
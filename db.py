from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

DATABASE_URL = "postgresql+psycopg2://project_2x74_user:2WDhGB0NCxNJ8UFuMScg3k3xfXShgpb7@dpg-dc4lv8m1egvs738v09qg-a.oregon-postgres.render.com/project_2x74"

engine = create_engine(DATABASE_URL)
session_local = sessionmaker(autocommit = False, autoflush= False, bind=engine)
base = declarative_base()


# def get_connection():
#     db = session_local()
#     try:
#         yield db
#     finally:
#         db.close
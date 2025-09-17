from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()

DATABASE_URL = "postgresql+psycopg://postgres:admin@127.0.0.1:5432/etl_sales"

engine = create_engine(DATABASE_URL, echo=True)  # echo=True para debug

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
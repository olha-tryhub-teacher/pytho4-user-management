from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from schemas import UserCreate
from database import SessionLocal, engine
from crud import create_user, get_user, get_all_users
import models

app = FastAPI()

models.Base.metadata.create_all(bind=engine)

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Ендпоінти FastAPI


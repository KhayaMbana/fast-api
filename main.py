
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List


import models, schemas
from database import engine, get_db


models.Base.metadata.create_all(bind=engine)


app = FastAPI()
#checkong CORS

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8081", "http://127.0.0.1:8081"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/items")
async def root():
    return {"message": "Hello World"}



@app.post("/speakers/", response_model=schemas.Speaker)
def create_speaker(speaker: schemas.SpeakerCreate, db: Session = Depends(get_db)):
    db_speaker = models.Speaker(**speaker.dict())
    db.add(db_speaker)
    db.commit()
    db.refresh(db_speaker)
    return db_speaker


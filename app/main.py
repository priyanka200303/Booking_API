from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from app import models
from app.database import engine, SessionLocal
from app.schemas import BookingCreate, BookingResponse
from app.crud import create_booking, get_bookings

models.Base.metadata.create_all(bind=engine)

app = FastAPI()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def home():
    return {"message": "Booking API is running"}


@app.post("/bookings/", response_model=BookingResponse)
def add_booking(
    booking: BookingCreate,
    db: Session = Depends(get_db)
):
    return create_booking(db, booking)


@app.get("/bookings/", response_model=list[BookingResponse])
def all_bookings(
    db: Session = Depends(get_db)
):
    return get_bookings(db)
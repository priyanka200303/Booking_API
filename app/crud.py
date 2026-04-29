from sqlalchemy.orm import Session
from app.models import Booking
from app.schemas import BookingCreate


def create_booking(db: Session, booking: BookingCreate):
    new_booking = Booking(
        customer_name=booking.customer_name,
        email=booking.email,
        booking_date=booking.booking_date,
        slot=booking.slot,
        status=booking.status
    )

    db.add(new_booking)
    db.commit()
    db.refresh(new_booking)

    return new_booking


def get_bookings(db: Session):
    return db.query(Booking).all()
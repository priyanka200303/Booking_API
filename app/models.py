from sqlalchemy import Column, Integer, String
from app.database import Base


class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)
    customer_name = Column(String, index=True)
    email = Column(String, unique=True, index=True)
    booking_date = Column(String)
    slot = Column(String)
    status = Column(String)
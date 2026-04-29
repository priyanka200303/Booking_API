from pydantic import BaseModel, EmailStr


class BookingCreate(BaseModel):
    customer_name: str
    email: EmailStr
    booking_date: str
    slot: str
    status: str


class BookingResponse(BookingCreate):
    id: int

    class Config:
        orm_mode = True
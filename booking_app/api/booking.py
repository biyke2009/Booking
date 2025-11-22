from fastapi import APIRouter, Depends, HTTPException, status
from booking_app.db.database import SessionLocal
from booking_app.db.schema import BookingSchema
from typing import List
from sqlalchemy.orm import Session
from booking_app.db.models import Booking


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


booking_router = APIRouter(prefix='/booking', tags=['Booking'])


@booking_router.post('/create', response_model=BookingSchema)
async def create_booking(booking_data: BookingSchema, db: Session = Depends(get_db)):
    booking_db = Booking(**booking_data.dict())
    db.add(booking_db)
    db.commit()
    db.refresh(booking_db)
    return booking_db


@booking_router.get('/list_booking', response_model=List[BookingSchema])
async def list_booking(db: Session = Depends(get_db)):
    return db.query(Booking).all()


@booking_router.get('/detail_booking/{booking_id}', response_model=BookingSchema)
async def detail_booking(booking_id: int, db: Session = Depends(get_db)):
    booking_db = db.query(Booking).filter(Booking.id == booking_id).first()
    if booking_db is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Booking not found'
        )
    return booking_db


@booking_router.put('/update/{booking_id}', response_model=BookingSchema)
async def update_booking(booking_id: int, booking_data: BookingSchema, db: Session = Depends(get_db)):
    booking_db = db.query(Booking).filter(Booking.id == booking_id).first()
    if booking_db is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Booking not found'
        )

    for key, value in booking_data.dict().items():
        setattr(booking_db, key, value)

    db.commit()
    db.refresh(booking_db)
    return booking_db


@booking_router.delete('/delete/{booking_id}')
async def delete_booking(booking_id: int, db: Session = Depends(get_db)):
    booking_db = db.query(Booking).filter(Booking.id == booking_id).first()
    if booking_db is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Booking not found'
        )

    db.delete(booking_db)
    db.commit()
    return {'detail': 'Booking deleted successfully'}

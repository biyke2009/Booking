from fastapi import APIRouter, Depends, HTTPException, status
from booking_app.db.database import SessionLocal
from booking_app.db.schema import HotelSchema
from sqlalchemy.orm import Session
from booking_app.db.models import Hotel



async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


hotel_router=APIRouter(prefix='/hotel',tags=['Hotel'])


@hotel_router.post('/create')
async def create_hotel(hotel_date:HotelSchema,db:Session=Depends(get_db)):
    hotel_db=Hotel(hotel_name=hotel_date.hotel_name)
    db.add(hotel_db)
    db.commit()
    db.refresh(hotel_db)
    return {'answer db': 'success created'}


@hotel_router.get('/get_list')
async def list_hotel(db:Session=Depends(get_db)):
    hotel_db=db.query(Hotel).all()
    return hotel_db


@hotel_router.get('/get_detail',response_model=HotelSchema)
async def detail_hotel(hotel_id:int,db:Session=Depends(get_db)):
    hotel_db=db.query(Hotel).filter(Hotel.id==hotel_id).first()
    if hotel_db is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Hotel Kyrgyz'
        )
    return hotel_db


@hotel_router.put('/update',response_model=HotelSchema)
async def update_hotel(hotel_id:int,hotel_data:HotelSchema,db:Session=Depends(get_db)):
    hotel_db=db.query(Hotel).filter(Hotel.id==hotel_id).first()
    if hotel_db is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Hotel Kyrgyz'
        )
    hotel_db.hotel_name=hotel_data.hotel_name
    db.commit()
    db.refresh(hotel_db)
    return hotel_db


@hotel_router.delete('/delete')
async def delete_hotel(hotel_id:int,db:Session=Depends(get_db)):
    hotel_db=db.query(Hotel).filter(Hotel.id==hotel_id).first()
    if hotel_db is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Hotel Kyrgyz'
        )
    db.delete(hotel_db)
    db.commit()
    return {'detail':'Успешно удалено'}
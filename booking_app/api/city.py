from fastapi import APIRouter, Depends, HTTPException, status
from booking_app.db.database import SessionLocal
from booking_app.db.schema import CitySchema
from sqlalchemy.orm import Session
from typing import List
from booking_app.db.models import City


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

city_router=APIRouter(prefix='/city',tags=['City'])


@city_router.post('/create')
async def create_city(city_data:CitySchema,db:SessionLocal=Depends(get_db)):
    city_db=City(**city_data.dict())
    db.add(city_db)
    db.commit()
    db.refresh(city_db)
    return city_db


@city_router.get('/list_city',response_model=List[CitySchema])
async def list_city(db:Session=Depends(get_db)):
    city_db=db.query(City).all()
    return city_db


@city_router.get('/detail_city',response_model=CitySchema)
async def detail_city(city_id:int,db:Session=Depends(get_db)):
    city_db=db.query(City).filter(City.id==city_id).first()
    if city_db is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='city Kyrgyz')


@city_router.put('/update',response_model=CitySchema)
async def update_city(city_id:int,db:Session=Depends(get_db)):
    city_db=db.query(City).filter(City.id==city_id).first()
    if city_db is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail='city Kyrgyz')
    city_db.city_name=city_data.city_name
    db.commit()
    db.refresh(city_db)
    return city_db


@city_router.delete('/delete')
async def delete_city(city_id:int,db:SessionLocal=Depends(get_db)):
    city_db=db.query(City).filter(City.id==city_id).first()
    if city_db is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='city Kyrgyz'
        )
    db.delete(city_db)
    db.commit()
    return {'detail':'Успешно удалено'}
from booking_app.db.schema import CountrySchema,CountryOutSchema
from fastapi import Depends,HTTPException,APIRouter
from booking_app.db.database import SessionLocal
from booking_app.db.models import Country
from booking_app.db.schema import CountrySchema
from sqlalchemy.orm import Session
from typing import List

country_router=APIRouter(prefix='/country', tags=['Country'])


async def get_db():
    db=Depends()
    try:
        yield db
    finally:
        db.close()


@country_router.post('country/')
async def country_create(country:CountrySchema,db:Session=Depends(get_db)):
    country_db=Country(**country.dict())
    db.add(country_db)
    db.commit()
    db.refresh(country_db)
    return country_db

@country_router.get('/',response_model=List[CountryOutSchema])
async def country_list(db:Session=Depends(get_db)):
    return db.query(Country).all()
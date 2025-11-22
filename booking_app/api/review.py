from fastapi import APIRouter, Depends, HTTPException, status
from booking_app.db.database import SessionLocal
from booking_app.db.schema import ReviewSchema
from typing import List
from sqlalchemy.orm import Session
from booking_app.db.models import Review


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


review_router = APIRouter(prefix='/review', tags=['Review'])


@review_router.post('/create', response_model=ReviewSchema)
async def create_review(review_data: ReviewSchema, db: Session = Depends(get_db)):
    review_db = Review(**review_data.dict())
    db.add(review_db)
    db.commit()
    db.refresh(review_db)
    return review_db


@review_router.get('/list_review', response_model=List[ReviewSchema])
async def list_review(db: Session = Depends(get_db)):
    reviews = db.query(Review).all()
    return reviews


@review_router.get('/detail_review/{review_id}', response_model=ReviewSchema)
async def detail_review(review_id: int, db: Session = Depends(get_db)):
    review_db = db.query(Review).filter(Review.id == review_id).first()
    if review_db is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Review not found'
        )
    return review_db


@review_router.put('/update/{review_id}', response_model=ReviewSchema)
async def update_review(review_id: int, review_data: ReviewSchema, db: Session = Depends(get_db)):
    review_db = db.query(Review).filter(Review.id == review_id).first()
    if review_db is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Review not found'
        )

    for key, value in review_data.dict().items():
        setattr(review_db, key, value)

    db.commit()
    db.refresh(review_db)
    return review_db


@review_router.delete('/delete/{review_id}')
async def delete_review(review_id: int, db: Session = Depends(get_db)):
    review_db = db.query(Review).filter(Review.id == review_id).first()
    if review_db is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Review not found'
        )

    db.delete(review_db)
    db.commit()
    return {'detail': 'Review deleted success'}

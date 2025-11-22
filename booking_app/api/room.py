from fastapi import APIRouter, Depends, HTTPException, status
from booking_app.db.database import SessionLocal
from booking_app.db.schema import RoomSchema
from sqlalchemy.orm import Session
from typing import List
from booking_app.db.models import Room


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


room_router = APIRouter(prefix="/room", tags=["Room"])


@room_router.post("/create", response_model=RoomSchema, status_code=status.HTTP_201_CREATED)
async def create_room(room_data: RoomSchema, db: Session = Depends(get_db)):
    room_db = Room(**room_data.dict())
    db.add(room_db)
    db.commit()
    db.refresh(room_db)
    return room_db


@room_router.get("/list_room", response_model=List[RoomSchema])
async def list_room(db: Session = Depends(get_db)):
    return db.query(Room).all()


@room_router.put("/update/{room_id}", response_model=RoomSchema)
async def update_room(room_id: int, room_data: RoomSchema, db: Session = Depends(get_db)):
    room_db = db.query(Room).filter(Room.id == room_id).first()
    if room_db is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Room not found")

    for key, value in room_data.dict().items():
        setattr(room_db, key, value)
    db.commit()
    db.refresh(room_db)
    return room_db


@room_router.delete("/delete/{room_id}")
async def delete_room(room_id: int, db: Session = Depends(get_db)):
    room_db = db.query(Room).filter(Room.id == room_id).first()
    if room_db is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Room not found")
    db.delete(room_db)
    db.commit()
    return {"message": "Room success deleted"}

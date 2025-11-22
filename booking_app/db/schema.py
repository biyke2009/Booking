from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from .models import RoleChoices


class CountrySchema(BaseModel):
    country_image:Optional[str]
    country_name:str

class CountryOutSchema(BaseModel):
    id: int
    country_image: Optional[str]
    country_name: str

class UserProfileSchema(BaseModel):
    id:int
    country_id:int
    first_name:str
    last_name:str
    username:str
    email:str
    password:str
    age:Optional[int]
    role:RoleChoices
    created_date:datetime
    password:str

    class Config:
        from_attributes=True


class UserProfileLoginSchema(BaseModel):
    username:str
    password:str

    class Config:
        from_attributes = True


class CitySchema(BaseModel):
    id:int
    city_image:Optional[str]
    city_name:str

    class Config:
        from_attributes = True


class ServiceSchema(BaseModel):
    id:int
    service_image:Optional[str]
    service_name:str
    city_hotel:str

    class Config:
        from_attributes = True

class HotelSchema(BaseModel):
    id:int
    hotel_name:str
    city_id:int
    country_id:int
    hotel_stars:int
    street:str
    postal_index:int
    description:str
    owner_id:int

    class Config:
        from_attributes = True


class BookingSchema(BaseModel):
    id:int
    room_id:int
    user_id:int
    status:str

    class Config:
        from_attributes = True


class RoomSchema(BaseModel):
    id:int
    room_type:str
    room_images:str
    hotel_id:int
    bed_type:str

    class Config:
        from_attributes = True


class ReviewSchema(BaseModel):
    id:int
    user_id:int
    hotel_id:int
    room_id:int

    class Config:
        from_attributes = True
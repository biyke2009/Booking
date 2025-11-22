from passlib.handlers.bcrypt import bcrypt
from booking_app.db.database import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Integer, DateTime, Enum, ForeignKey, DECIMAL, Text, Boolean
from typing import Optional, List
from datetime import datetime
from enum import Enum as PyEnum



class RoleChoices(str, PyEnum):
    client = 'client'
    owner = 'owner'


class Country(Base):
    __tablename__ = 'country'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    country_image: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    country_name: Mapped[str] = mapped_column(String(32), unique=True)

    user_country: Mapped[List['UserProfile']] = relationship(
        'UserProfile',
        back_populates='country',
        cascade='all, delete-orphan'
    )

    country_hotels: Mapped[List['Hotel']] = relationship(
        'Hotel',
        back_populates='country',
        cascade='all, delete-orphan'
    )


class UserProfile(Base):
    __tablename__ = 'userprofile'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    country_id: Mapped[int] = mapped_column(ForeignKey('country.id'))
    country: Mapped[Country] = relationship('Country', back_populates='user_country')

    first_name: Mapped[str] = mapped_column(String(30))
    last_name: Mapped[str] = mapped_column(String(50))
    username: Mapped[str] = mapped_column(String(50), unique=True)
    email: Mapped[str] = mapped_column(String, unique=True)
    password: Mapped[str] = mapped_column(String, nullable=False)
    age: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    phone_number: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    role: Mapped[RoleChoices] = mapped_column(Enum(RoleChoices), default=RoleChoices.client)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    owner_hotels: Mapped[List['Hotel']] = relationship(
        back_populates='owner',
        cascade='all, delete-orphan'
    )
    user_token:Mapped[List['RefreshToken']]=relationship('RefreshToken',back_populates='user_token',
                                                         cascade='all, delete-orphan')



    def set_password(self,password: str ):
        self.password=bcrypt.hash(password)


    def __str__(self):
        return f'{self.first_name},{self.last_name}'


class RefreshToken(Base):
    __tablename__ = 'refresh_token'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column("user_profile.id")
    user: Mapped['UserProfile'] = relationship(UserProfile, back_populates='user_token')
    tokens:Mapped['RefreshToken'] =relationship("RefreshToken", back_populates="user")
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)



class City(Base):
    __tablename__ = 'city'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    city_image: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    city_name: Mapped[str] = mapped_column(String(32), unique=True)

    hotels: Mapped[List['Hotel']] = relationship(
        'Hotel',
        back_populates='city',
        cascade='all, delete-orphan'
    )


class Service(Base):
    __tablename__ = 'service'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    service_image: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    service_name: Mapped[str] = mapped_column(String(32), nullable=True)

    hotels: Mapped[List['Hotel']] = relationship(
        'Hotel',
        back_populates='service',
        cascade='all, delete-orphan'
    )


class Hotel(Base):
    __tablename__ = 'hotel'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    hotel_name: Mapped[str] = mapped_column(String(64))
    hotel_stars: Mapped[int] = mapped_column(Integer)
    street: Mapped[str] = mapped_column(String(100))
    postal_index: Mapped[int] = mapped_column(Integer)
    description: Mapped[str] = mapped_column(Text)

    city_id: Mapped[int] = mapped_column(Integer,ForeignKey('city.id'))
    country_id: Mapped[int] = mapped_column(Integer,ForeignKey('country.id'))
    owner_id: Mapped[int] = mapped_column(Integer,ForeignKey('userprofile.id'))
    service_id: Mapped[Optional[int]] = mapped_column(ForeignKey('service.id'), nullable=True)

    city: Mapped['City'] = relationship('City', back_populates='hotels')
    country: Mapped['Country'] = relationship('Country', back_populates='country_hotels')
    owner: Mapped['UserProfile'] = relationship('UserProfile', back_populates='owner_hotels')
    service: Mapped[Optional['Service']] = relationship('Service', back_populates='hotels')


class Booking(Base):
    __tablename__ = 'booking'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    room_id:Mapped[int]=mapped_column(Integer,ForeignKey('room.id'))
    user_id :Mapped[int]=mapped_column(Integer,ForeignKey('userprofile.id'))


    status:Mapped[str]=mapped_column(String(20),default='pending')
    room:Mapped['Room']=relationship('Room',back_populates='room')



class Room(Base):
    __tablename__='room'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    room_type:Mapped[str]=mapped_column(String(100))
    room_images:Mapped[Optional[str]]=mapped_column(String,nullable=True)
    hotel_id:Mapped[int]=mapped_column(Integer,ForeignKey('room.id'))

    bed_type:Mapped[str]=mapped_column(String(100))

    hotel:Mapped['Hotel']=relationship('Hotel',back_populates='room')
    booking:Mapped['Booking']=relationship('Booking',back_populates='booking')


class Review(Base):
    __tablename__ = 'review'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id = mapped_column(Integer,ForeignKey('userprofile.id'))
    hotel_id:Mapped[int]=mapped_column(ForeignKey('hotel.id'))
    room_id:Mapped[int]=mapped_column(ForeignKey('room.id'))




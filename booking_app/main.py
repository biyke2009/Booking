from booking_app.api import country, city, hotel,booking,review,room,auth
from fastapi import FastAPI
import uvicorn
from starlette.middleware.sessions import SessionMiddleware
from booking_app.config import SECRET_KEY
from booking_app.api import social_auth

hotel_app=FastAPI()
hotel_app.include_router(country.country_router)
hotel_app.include_router(city.city_router)
hotel_app.include_router(hotel.hotel_router)
hotel_app.include_router(booking.booking_router)
hotel_app.include_router(review.review_router)
hotel_app.include_router(room.room_router)
hotel_app.include_router(auth.auth_router)
hotel_app.include_router(social_auth.social_router)
hotel_app.add_middleware(SessionMiddleware, secret_key=SECRET_KEY)




if __name__=='__main__':
    uvicorn.run(hotel_app,host='127.0.0.1',port=8001)
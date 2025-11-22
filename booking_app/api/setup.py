from .views import UserProfileAdmin, BookingAdmin, CityAdmin, CountryAdmin, HotelAdmin, ReviewAdmin, RoomAdmin
from fastapi import FastAPI
from sqladmin import Admin
from booking_app.db.database import engine


def setup_admin(booking_app:FastAPI):
    admin=Admin(booking_app,engine)
    admin.add_view(UserProfileAdmin)
    admin.add_view(BookingAdmin)
    admin.add_view(CityAdmin)
    admin.add_view(CountryAdmin)
    admin.add_view(HotelAdmin)
    admin.add_view(ReviewAdmin)
    admin.add_view(RoomAdmin)
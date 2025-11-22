from booking_app.db.models import UserProfile,Booking,City,Country,Hotel,Review,Room,Service
from sqlalchemy import ModelView

class UserProfileAdmin(ModelView,model=UserProfile):
    column_list=[UserProfile.first_name,UserProfile.last_name]


class BookingAdmin(ModelView, model=Booking):
    column_list=[Booking.id.Booking.booking_name]


class CityAdmin(ModelView,model=City):
    column_list=[City.id.City.city_name]


class CountryAdmin(ModelView,model=Country):
    column_list=[Country.id.Country.country_name]


class HotelAdmin(ModelView,model=Hotel):
    column_list=[Hotel.id.Hotel.hotel_name]


class ReviewAdmin(ModelView,model=Review):
    column_list=[Review.id.Review.review_name]


class RoomAdmin(ModelView,model=Room):
    column_list=[Room.id.Room.room_name]




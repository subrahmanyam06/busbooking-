from django import forms
from .models import Route, Bus, Trip, User, NewUser, Seat, Booking, Passenger


class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["username", "password"]


class NewUserForm(forms.ModelForm):
    class Meta:
        model = NewUser
        fields = ["email", "otp", "username"]


class RouteForm(forms.ModelForm):
    class Meta:
        model = Route
        fields = ["source", "destination"]


class BusForm(forms.ModelForm):
    class Meta:
        model = Bus
        fields = ["bus_name", "bus_number", "fare", "total_no_of_seats"]


class TripForm(forms.ModelForm):
    class Meta:
        model = Trip
        fields = ["bus", "route", "travel_date", "departure_time", "arrival_time"]


class SeatForm(forms.ModelForm):
    class Meta:
        model = Seat
        fields = ["trip", "seat_number"]


class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ["user", "trip", "total_amount"]


class PassengerForm(forms.ModelForm):
    class Meta:
        model = Passenger
        fields = ["booking", "seat", "name", "age", "gender", "email_id"]

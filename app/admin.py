from django.contrib import admin
from .models import Route, Bus, Trip, User, NewUser, Seat, Booking, Passenger
admin.site.register(Route)
admin.site.register(Bus)
admin.site.register(Trip)
admin.site.register(User)
admin.site.register(NewUser)
admin.site.register(Seat)
admin.site.register(Booking)
admin.site.register(Passenger)

# Register your models here.

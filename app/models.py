from django.db import models


class Route(models.Model):
    source = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.source} → {self.destination}"


class Bus(models.Model):
    bus_name = models.CharField(max_length=100)
    bus_number = models.CharField(max_length=20)
    total_no_of_seats = models.IntegerField(default=50)
    fare = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.bus_name} ({self.bus_number})"


class Trip(models.Model):
    bus = models.ForeignKey(Bus, on_delete=models.CASCADE)
    route = models.ForeignKey(Route, on_delete=models.CASCADE)
    travel_date = models.DateField(null=True, blank=True)
    departure_time = models.TimeField()
    arrival_time = models.TimeField()

    def __str__(self):
        return f"{self.bus.bus_name} - {self.route.source} to {self.route.destination} on {self.travel_date}"


class User(models.Model):
    username = models.CharField(max_length=100, unique=True)
    password = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    
    def __str__(self):
        return self.username


class NewUser(models.Model):
    email = models.EmailField(unique=True)
    otp = models.IntegerField()
    username = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.username} - {self.email}"


class Booking(models.Model):
    trip = models.ForeignKey(Trip, on_delete=models.CASCADE) 
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    booked_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Booking #{self.id} - {self.user.username} - {self.trip}"


class Seat(models.Model):
    trip = models.ForeignKey(Trip, on_delete=models.CASCADE)
    seat_number = models.IntegerField() 
    is_selected = models.BooleanField(default=False)
    
    def __str__(self):
        return f"Seat {self.seat_number} - {'Booked' if self.is_selected else 'Available'}"  


class Passenger(models.Model):
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE) 
    seat = models.ForeignKey(Seat, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    gender = models.CharField(max_length=10, choices=[('Male','Male'),('Female','Female'),('Other','Other')])
    email_id = models.EmailField()

    def __str__(self):
        return f"{self.name} ({self.gender}) - Seat {self.seat.seat_number}"

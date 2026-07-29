from django.shortcuts import render, redirect
from .models import User, NewUser, Route, Bus, Trip, Seat, Booking, Passenger
import random
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import timedelta
from datetime import datetime
from dotenv import load_dotenv
import os


load_dotenv()  # load variables from .env


def send_email(subject, message, to_email):
    try:
        sender = os.environ.get("sender") or "busbookproject@gmail.com"
        password = os.environ.get("password") or "lvhqivgdkgqloxlz"
        password = password.replace(" ", "")

        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(sender, password)

        msg = MIMEMultipart()
        msg['From'] = sender
        msg['To'] = to_email
        msg['Subject'] = subject
        msg.attach(MIMEText(message, 'plain'))

        server.sendmail(sender, to_email, msg.as_string())
        server.quit()
        print(f"Email sent to {to_email}")
    except Exception as e:
        print(f"Email sending failed: {str(e)}")



def landing(request):
    return render(request, "landing.html")


def user_choice(request):
    if request.method == "POST":
        role = request.POST.get("role")
        if role == "user":
            return redirect("user_entry")
        if role == "admin":
            return redirect("admin_login")
    return render(request, "role_choice.html")


def user_entry(request):
    return render(request, "user_entry.html")


def login_user(request):
    context = {}
    if request.method == "POST":
        uname = request.POST.get("username")
        pwd = request.POST.get("password")
        try:
            user = User.objects.get(username=uname)
            if user.password == pwd:
                request.session["user_id"] = user.id
                return redirect("search_bus")
            else:
                context["error"] = "Incorrect password"
        except User.DoesNotExist:
            context["error"] = "User not found"
    return render(request, "login.html", context)


def register_user(request):
    context = {}
    if request.method == "POST":
        uname = request.POST.get("username")
        email = request.POST.get("email")
        pwd = request.POST.get("password")
        otp = random.randint(1000, 9999)

        NewUser.objects.create(username=uname, email=email, otp=otp)
        send_email("OTP Verification", f"Your OTP is: {otp}", email)

        request.session['temp_username'] = uname
        request.session['temp_password'] = pwd

        return redirect("verify_otp")
    return render(request, "register.html", context)


def verify_otp(request):
    context = {}
    uname = request.session.get("temp_username")
    pwd = request.session.get("temp_password")

    if not uname or not pwd:
        return redirect("register_user")

    try:
        temp_user = NewUser.objects.get(username=uname)
        context["demo_otp"] = temp_user.otp
    except NewUser.DoesNotExist:
        context["error"] = "OTP expired. Register again."

    if request.method == "POST":
        entered_otp = request.POST.get("otp")
        try:
            temp_user = NewUser.objects.get(username=uname)
            if str(temp_user.otp) == entered_otp:
                User.objects.create(username=uname, password=pwd, email=temp_user.email)
                temp_user.delete()
                del request.session['temp_username']
                del request.session['temp_password']
                return redirect("login_user")
            else:
                context["error"] = "Invalid OTP"
        except NewUser.DoesNotExist:
            context["error"] = "OTP expired. Register again."

    return render(request, "verify_otp.html", context)


def logout_view(request):
    request.session.flush()
    return redirect("landing")


def admin_login(request):
    context = {}
    if request.method == "POST":
        uname = request.POST.get("username")
        pwd = request.POST.get("password")
        if uname == "admin" and pwd == "admin123":
            request.session["admin"] = True
            return redirect("admin_dashboard")
        else:
            context["error"] = "Invalid admin credentials"
    return render(request, "admin_login.html", context)


def admin_dashboard(request):
    if not request.session.get("admin"):
        return redirect("admin_login")
    return render(request, "admin_dashboard.html")


def add_route(request):
    from .forms import RouteForm
    context = {}
    if request.method == "POST":
        form = RouteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("admin_dashboard")
    else:
        form = RouteForm()
    context["form"] = form
    return render(request, "add_route.html", context)


def add_bus(request):
    from .forms import BusForm
    context = {}
    if request.method == "POST":
        form = BusForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("admin_dashboard")
    else:
        form = BusForm()
    context["form"] = form
    return render(request, "add_bus.html", context)


def add_trip(request):
    from .forms import TripForm
    context = {}

    if request.method == "POST":
        form = TripForm(request.POST)
        if form.is_valid():
            base_trip = form.save(commit=False)
            route = base_trip.route
            bus = base_trip.bus
            start_date = base_trip.travel_date

            for i in range(365):
                day = start_date + timedelta(days=i)
                trip = Trip.objects.create(
                    route=route,
                    bus=bus,
                    travel_date=day,
                    departure_time=base_trip.departure_time,
                    arrival_time=base_trip.arrival_time
                )
                for s in range(1, bus.total_no_of_seats + 1):
                    Seat.objects.create(trip=trip, seat_number=s, is_selected=False)

            return redirect("admin_dashboard")
    else:
        form = TripForm()

    context["form"] = form
    return render(request, "add_trip.html", context)


def search_bus(request):
    trips = []
    if request.method == "POST":
        source = request.POST.get("source")
        destination = request.POST.get("destination")
        date_value = request.POST.get("travel_date")
        try:
            travel_date = datetime.strptime(date_value, "%Y-%m-%d").date()
        except:
            travel_date = None
        if travel_date:
            trips = Trip.objects.filter(
                route__source__iexact=source,
                route__destination__iexact=destination,
                travel_date=travel_date
            )

    return render(request, "search_bus.html", {"trips": trips})


def select_trip(request, trip_id):
    context = {}
    try:
        trip = Trip.objects.get(id=trip_id)
        seats = Seat.objects.filter(trip=trip).order_by('seat_number')

        context["trip"] = trip
        context["seats"] = seats

        if request.method == "POST":
            selected_seats = request.POST.getlist("seats")
            if not selected_seats:
                context["error"] = "Please select at least one seat"
                return render(request, "select_trip.html", context)

            user = User.objects.get(id=request.session["user_id"])
            total_amount = len(selected_seats) * trip.bus.fare

            booking = Booking.objects.create(
                user=user,
                trip=trip,
                total_amount=total_amount
            )

            for seat_no in selected_seats:
                seat = Seat.objects.get(trip=trip, seat_number=int(seat_no))
                seat.is_selected = True
                seat.save()

                Passenger.objects.create(
                    booking=booking,
                    seat=seat,
                    name=request.POST.get(f"name_{seat_no}"),
                    age=request.POST.get(f"age_{seat_no}"),
                    gender=request.POST.get(f"gender_{seat_no}"),
                    email_id=request.POST.get(f"email_{seat_no}")
                )

            send_email(
                "Bus Ticket Confirmation",
                f"Dear {user.username}, your booking is confirmed.\n"
                f"Route: {trip.route.source} → {trip.route.destination}\n"
                f"Date: {trip.travel_date}\n"
                f"Seats: {', '.join(selected_seats)}\n"
                f"Total Amount: ₹{total_amount}",
                user.email
            )

            return redirect("booking_confirmation", booking_id=booking.id)
    except Exception as e:
        context["error"] = str(e)

    return render(request, "select_trip.html", context)


def booking_confirmation(request, booking_id):
    context = {}
    try:
        booking = Booking.objects.get(id=booking_id)
        passengers = Passenger.objects.filter(booking=booking)

        context["booking"] = booking
        context["passengers"] = passengers

    except Booking.DoesNotExist:
        context["error"] = "Booking not found"

    return render(request, "booking_confirmation.html", context)

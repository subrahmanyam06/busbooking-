"""
URL configuration for proj project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from app import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path("", views.landing, name="landing"),
    path("choose/", views.user_choice, name="user_choice"),
    path("user-entry/", views.user_entry, name="user_entry"),
    path("login-user/", views.login_user, name="login_user"),
    path("register-user/", views.register_user, name="register_user"),
    path("verify-otp/", views.verify_otp, name="verify_otp"),
    path("logout/", views.logout_view, name="logout"),
    path("admin-login/", views.admin_login, name="admin_login"),
    path("admin-dashboard/", views.admin_dashboard, name="admin_dashboard"),
    path("add-route/", views.add_route, name="add_route"),
    path("add-bus/", views.add_bus, name="add_bus"),
    path("add-trip/", views.add_trip, name="add_trip"),
    path("search-bus/", views.search_bus, name="search_bus"),
    path("select-trip/<int:trip_id>/", views.select_trip, name="select_trip"),
    path('booking_confirmation/<int:booking_id>/', views.booking_confirmation, name='booking_confirmation'),

]

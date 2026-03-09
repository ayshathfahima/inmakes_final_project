from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from patient.models import Appointment
from .models import Facility

# Admin Dashboard — show counts of users and appointments
@login_required
def admin_dashboard(request):
    total_users = User.objects.count()
    total_appointments = Appointment.objects.count()
    return render(request, 'adminpanel/dashboard.html', {
        "total_users": total_users,
        "total_appointments": total_appointments
    })


# User Management — view all users
@login_required
def user_management(request):
    users = User.objects.all()
    return render(request, 'adminpanel/users.html', {"users": users})


# Appointment Management — view all appointments
@login_required
def manage_appointments(request):
    appointments = Appointment.objects.all()
    return render(request, 'adminpanel/appointments.html', {"appointments": appointments})


# Facility Management — view all facilities
@login_required
def manage_facilities(request):
    facilities = Facility.objects.all()
    return render(request, 'adminpanel/facilities.html', {"facilities": facilities})


# Add Facility
@login_required
def add_facility(request):
    if request.method == "POST":
        name = request.POST.get("name")
        location = request.POST.get("location")
        description = request.POST.get("description")
        Facility.objects.create(name=name, location=location, description=description)
        return redirect("manage_facilities")
    return render(request, 'adminpanel/add_facility.html')


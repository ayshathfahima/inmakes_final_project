from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import Appointment
from .models import Appointment

# Patient Dashboard — shows all appointments
@login_required
def patient_dashboard(request):
    appointments = Appointment.objects.filter(patient=request.user)
    return render(request, 'patient/dashboard.html', {"appointments": appointments})


# Book Appointment Page
@login_required
def appointments(request):
    # Get all doctors to populate the dropdown
    doctors = User.objects.filter(profile__role='doctor')

    if request.method == "POST":
        doctor_id = request.POST.get("doctor")  # this should be the id of the doctor
        date = request.POST.get("date")
        time = request.POST.get("time")
        symptoms = request.POST.get("symptoms")

        try:
            doctor = User.objects.get(id=doctor_id)  # ✅ Get User instance
        except User.DoesNotExist:
            return redirect("appointments")  # fallback if doctor not found

        Appointment.objects.create(
            patient=request.user,
            doctor=doctor,
            date=date,
            time=time,
            symptoms=symptoms
        )

        return redirect("patient_dashboard")

    return render(request, "patient/appointments.html", {"doctors": doctors})


# Medical History — placeholder for now
@login_required
def medical_history(request):
    # You can later fetch actual patient records here
    return render(request, 'patient/history.html')


# Billing — placeholder for now
@login_required
def billing(request):
    # You can later fetch actual billing info here
    return render(request, 'patient/billing.html')

from .models import Appointment, MedicalHistory

@login_required
def medical_history(request):
    history = MedicalHistory.objects.filter(patient=request.user).order_by('-date')
    return render(request, 'patient/history.html', {"history": history})





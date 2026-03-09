from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from patient.models import Appointment, MedicalHistory
from django.contrib.auth.models import User
from .models import Prescription  # if using doctor prescriptions

# Doctor Dashboard — shows all appointments assigned to this doctor
@login_required
def doctor_dashboard(request):
    # Filter appointments where doctor matches the logged-in user
    appointments = Appointment.objects.filter(doctor=request.user)
    return render(request, 'doctor/dashboard.html', {"appointments": appointments})


# View patient details, appointments, and medical history
@login_required
def doctor_appointments(request, patient_id):
    patient = get_object_or_404(User, id=patient_id)
    appointments = Appointment.objects.filter(patient=patient, doctor=request.user)
    history = MedicalHistory.objects.filter(patient=patient).order_by('-date')

    return render(request, 'doctor/appointments.html', {
        "patient": patient,
        "appointments": appointments,
        "history": history
    })


# Add medical history / prescription
@login_required
def prescribe(request, appointment_id):
    appointment = get_object_or_404(Appointment, id=appointment_id)

    if request.method == "POST":
        diagnosis = request.POST.get("diagnosis")
        medications = request.POST.get("medications")
        notes = request.POST.get("notes")

        # Save to medical history
        MedicalHistory.objects.create(
            patient=appointment.patient,
            diagnosis=diagnosis,
            medications=medications,
            notes=notes
        )

        # Optional: Save a Prescription object
        # Prescription.objects.create(
        #     doctor=request.user,
        #     patient=appointment.patient,
        #     appointment=appointment,
        #     medication=medications,
        #     dosage=diagnosis,  # or separate field
        #     notes=notes
        # )

        # Mark appointment as completed
        appointment.status = 'completed'
        appointment.save()

        return redirect("doctor_appointments", patient_id=appointment.patient.id)

    return render(request, 'doctor/prescribe.html', {"appointment": appointment})

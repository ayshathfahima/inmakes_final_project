from django.db import models
from django.contrib.auth.models import User
from patient.models import Appointment

class Prescription(models.Model):
    doctor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='doctor_prescriptions')
    patient = models.ForeignKey(User, on_delete=models.CASCADE, related_name='patient_prescriptions')
    appointment = models.ForeignKey(Appointment, on_delete=models.CASCADE, related_name='prescriptions')
    date = models.DateField(auto_now_add=True)
    medication = models.TextField()
    dosage = models.TextField()
    notes = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.patient.username} prescribed by {self.doctor.username} on {self.date}"

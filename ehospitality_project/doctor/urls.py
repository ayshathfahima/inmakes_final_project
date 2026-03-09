from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.doctor_dashboard, name='doctor_dashboard'),
    path('appointments/<int:patient_id>/', views.doctor_appointments, name='doctor_appointments'),
    path('prescribe/<int:appointment_id>/', views.prescribe, name='prescribe'),  # ✅ use appointment_id
]

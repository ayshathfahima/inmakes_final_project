
from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.patient_dashboard, name='patient_dashboard'),
    path('appointments/', views.appointments, name='book_appointment'),
    path('history/', views.medical_history, name='medical_history'),
    path('billing/', views.billing, name='billing'),
]
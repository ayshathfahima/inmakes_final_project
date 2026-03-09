
from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('users/', views.user_management, name='user_management'),
    path('appointments/', views.manage_appointments, name='manage_appointments'),
    path('facilities/', views.manage_facilities, name='manage_facilities'),
    path('facilities/add/', views.add_facility, name='add_facility'),
]

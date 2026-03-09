from django.contrib import admin
from django.urls import path, include
from . import views

from django.contrib.auth import views as auth_views
urlpatterns = [
    path('', views.home, name='home'),
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('patient/', include('patient.urls')),
    path('doctor/', include('doctor.urls')),
    path('adminpanel/', include('adminpanel.urls')),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
]




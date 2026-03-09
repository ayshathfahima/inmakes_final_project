from django.shortcuts import render, redirect

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.models import User
from .models import Profile

from django.contrib.auth.models import User
from .models import Profile

def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")
        role = request.POST.get("role")

        if password1 != password2:
            messages.error(request, "Passwords do not match")
            return redirect('register')

        # Create user (signal creates profile automatically)
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password1
        )

        # Update profile role
        user.profile.role = role
        user.profile.save()

        messages.success(request, "Account created successfully!")
        return redirect('login')

    return render(request, 'accounts/register.html')



def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, "Login successful!")

            # Get user role from Profile model
            role = user.profile.role

            # Redirect based on role
            if role == "patient":
                return redirect('patient_dashboard')

            elif role == "doctor":
                return redirect('doctor_dashboard')

            elif role == "admin":
                return redirect('admin_dashboard')

            # Default fallback
            return redirect('home')

        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'accounts/login.html')


def logout_view(request):
    logout(request)
    messages.info(request, "Logged out successfully")
    return redirect('login')







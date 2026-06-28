from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login , logout
from django.contrib.auth.models import User
from django.urls import reverse
from .forms import RegisterForm


def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user =authenticate(request, username=username, password=password)
        print(f"User authenticated: {user}")  # Debugging line
        if user is not None:
            print(f"Logging in user: {user}")  # Debugging line
            login(request, user)
            return redirect('dashboard')  # Redirect to a success page.
        else:
            # Return an 'invalid login' error message.
            return render(request, 'login.html', {'error': 'Invalid username or password.'})
    return render(request, 'login.html')

def register_view(request):
    if request.method == 'POST':
        # Handle registration logic here
        form = RegisterForm(request.POST)
        print("POST request received for registration")
        if form.is_valid():
            print("Form is valid")
            user = form.save()
            login(request, user)
            return redirect('dashboard')  # Redirect to a success page.
    else:
        print("GET request received for registration")
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')  # Redirect to a success page.
    
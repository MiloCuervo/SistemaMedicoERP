from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import LoginForm
from .models import User

# Create your views here.
def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')  # Redirect to home if already logged in
    
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('dashboard')  # Redirect to home after successful login
            else:
                messages.error(request, 'Invalid username or password.') # This message will be shown if authentication fails
        else:
            messages.error(request, 'Please correct the errors below.') # This message will be shown if the form is not valid (e.g., missing fields)
    else:
        form = LoginForm()

    return render(request, 'users/login.html', {'form': form})

@login_required
def logout_view(request):
    logout(request)
    messages.success(request, 'You have been logged out successfully.') # This message will be shown after successful logout
    return redirect('login')  # Redirect to login page after logout
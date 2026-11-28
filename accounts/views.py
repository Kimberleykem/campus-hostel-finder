from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import CustomRegistrationForm
from .models import UserProfile

def register_view(request):
    if request.method == 'POST':
        form = CustomRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            role = form.cleaned_data.get('role')
            phone = form.cleaned_data.get('phone_number')

            UserProfile.objects.create(user=user, role=role, phone_number=phone)
            messages.success(request, "Account created successfully! Please sign in.")
            return redirect('login')
    else:
        form = CustomRegistrationForm()
    return render(request, 'accounts/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)

            profile = UserProfile.objects.filter(user=user).first()
            request.session['user_role'] = profile.role if profile else 'student'
            return redirect('dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'accounts/login.html', {'form': form})

def logout_view(request):
    if request.method == 'POST':
        logout(request)
        return redirect('login')

@login_required
def dashboard_view(request):
    visits = request.session.get('visits', 0) + 1
    request.session['visits'] = visits
    role = request.session.get('user_role', 'student')

    return render(request, 'accounts/dashboard.html', {
        'role': role,
        'visits': visits,
    })
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .forms import PatientRegistrationForm


def register(request):
    if request.method == 'POST':
        form = PatientRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/accounts/login/')
    else:
        form = PatientRegistrationForm()

    return render(request, 'accounts/register.html', {'form': form})


def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('/dashboard/')

    return render(request, 'accounts/login.html')


def user_logout(request):
    logout(request)
    return redirect('/accounts/login/')

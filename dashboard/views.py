from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from accounts.models import Patient, UserProfile
from appointments.models import Appointment  # import appointments

@login_required
def dashboard_redirect(request):
    profile = UserProfile.objects.get(user=request.user)

    if profile.role == 'PATIENT':
        return redirect('patient_dashboard')
    elif profile.role == 'DOCTOR':
        return redirect('doctor_dashboard')
    elif profile.role == 'ADMIN':
        return redirect('admin_dashboard')

    return redirect('/accounts/login/')


@login_required
def patient_dashboard(request):
    # Ensure patient profile exists
    patient, created = Patient.objects.get_or_create(user=request.user)

    # Get all appointments for this patient
    appointments = Appointment.objects.filter(patient=patient).order_by('-date', '-time')

    return render(request, 'dashboard/patient_dashboard.html', {
        'patient': patient,
        'appointments': appointments
    })


@login_required
def doctor_dashboard(request):
    return render(request, 'dashboard/doctor_dashboard.html')


@login_required
def admin_dashboard(request):
    return render(request, 'dashboard/admin_dashboard.html')

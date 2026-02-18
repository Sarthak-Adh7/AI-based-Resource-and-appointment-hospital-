from django.contrib import admin
from .models import Patient, UserProfile

admin.site.register(Patient)
admin.site.register(UserProfile)

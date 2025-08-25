from django.contrib import admin
from .models import User, EmployeeProfile, StudentProfile
admin.site.register(User)
admin.site.register(EmployeeProfile)
admin.site.register(StudentProfile)

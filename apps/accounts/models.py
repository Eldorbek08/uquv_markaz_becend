from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    class Roles(models.TextChoices):
        SUPERADMIN = "superadmin", "Super Admin"
        ADMIN = "admin", "Administrator"
        TEACHER = "teacher", "Teacher"
        ACCOUNTANT = "accountant", "Accountant"
        STUDENT = "student", "Student"
    role = models.CharField(max_length=20, choices=Roles.choices, default=Roles.ADMIN)
    phone = models.CharField(max_length=20, unique=True, null=True, blank=True)

class EmployeeProfile(models.Model):
    user = models.OneToOneField('accounts.User', on_delete=models.CASCADE, related_name='employee_profile')
    position = models.CharField(max_length=120, blank=True)
    passport_info = models.CharField(max_length=120, blank=True)

class StudentProfile(models.Model):
    user = models.OneToOneField('accounts.User', on_delete=models.CASCADE, related_name='student_profile')
    parent_name = models.CharField(max_length=120, blank=True)
    parent_phone = models.CharField(max_length=20, blank=True)
    address = models.CharField(max_length=255, blank=True)
    birth_date = models.DateField(null=True, blank=True)
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)

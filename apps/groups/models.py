from django.db import models
from apps.core.models import TimeStampedModel

class Group(TimeStampedModel):
    name = models.CharField(max_length=120)
    course = models.ForeignKey('courses.Course', on_delete=models.PROTECT, related_name='groups')
    teacher = models.ForeignKey('accounts.User', on_delete=models.PROTECT, related_name='teaching_groups')
    status = models.CharField(max_length=20, default='planning')
    planned_start = models.DateField(null=True, blank=True)
    planned_end = models.DateField(null=True, blank=True)
    actual_start = models.DateField(null=True, blank=True)
    actual_end = models.DateField(null=True, blank=True)
    room = models.ForeignKey('rooms.Room', on_delete=models.SET_NULL, null=True, blank=True)

class GroupStudent(TimeStampedModel):
    group = models.ForeignKey(Group, on_delete=models.CASCADE, related_name='members')
    student = models.ForeignKey('accounts.User', on_delete=models.CASCADE, related_name='enrollments')
    joined_at = models.DateField(auto_now_add=True)
    left_at = models.DateField(null=True, blank=True)
    is_active = models.BooleanField(default=True)

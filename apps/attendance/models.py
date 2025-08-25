from django.db import models
from apps.core.models import TimeStampedModel

class AttendanceSession(TimeStampedModel):
    group = models.ForeignKey('groups.Group', on_delete=models.CASCADE, related_name='attendance_sessions')
    date = models.DateField()
    taken_by = models.ForeignKey('accounts.User', on_delete=models.SET_NULL, null=True, related_name='attendance_taken')

class AttendanceRecord(TimeStampedModel):
    STATUS = (
        ('present','Present'),
        ('absent','Absent'),
        ('excused','Excused'),
    )
    session = models.ForeignKey(AttendanceSession, on_delete=models.CASCADE, related_name='records')
    student = models.ForeignKey('accounts.User', on_delete=models.CASCADE, related_name='attendance_records')
    status = models.CharField(max_length=20, choices=STATUS, default='present')
    comment = models.CharField(max_length=255, blank=True)

from django.db import models
from apps.core.models import TimeStampedModel

class StaffTask(TimeStampedModel):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    assigned_by = models.ForeignKey('accounts.User', on_delete=models.SET_NULL, null=True, related_name='assigned_tasks')
    assigned_to = models.ForeignKey('accounts.User', on_delete=models.SET_NULL, null=True, related_name='tasks')
    due_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, default='open')

class StudentAssignment(TimeStampedModel):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    group = models.ForeignKey('groups.Group', on_delete=models.CASCADE, related_name='assignments')
    created_by = models.ForeignKey('accounts.User', on_delete=models.SET_NULL, null=True)
    due_date = models.DateField(null=True, blank=True)

class AssignmentSubmission(TimeStampedModel):
    assignment = models.ForeignKey(StudentAssignment, on_delete=models.CASCADE, related_name='submissions')
    student = models.ForeignKey('accounts.User', on_delete=models.CASCADE)
    file = models.FileField(upload_to='submissions/', null=True, blank=True)
    comment = models.CharField(max_length=255, blank=True)
    score = models.FloatField(null=True, blank=True)
    submitted_at = models.DateTimeField(auto_now_add=True)
    reviewed_by = models.ForeignKey('accounts.User', on_delete=models.SET_NULL, null=True, related_name='reviewed_submissions')

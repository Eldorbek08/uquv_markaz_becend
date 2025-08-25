from django.db import models
from apps.core.models import TimeStampedModel

class Exam(TimeStampedModel):
    group = models.ForeignKey('groups.Group', on_delete=models.CASCADE, related_name='exams')
    type = models.CharField(max_length=50, default='quiz')
    date = models.DateField()
    max_score = models.PositiveIntegerField(default=100)
    created_by = models.ForeignKey('accounts.User', on_delete=models.SET_NULL, null=True)

class ExamResult(TimeStampedModel):
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE, related_name='results')
    student = models.ForeignKey('accounts.User', on_delete=models.CASCADE, related_name='exam_results')
    score = models.FloatField(default=0)
    grade = models.CharField(max_length=2, blank=True)
    comment = models.CharField(max_length=255, blank=True)

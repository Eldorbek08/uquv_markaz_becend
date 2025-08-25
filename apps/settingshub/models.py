from django.db import models
from apps.core.models import TimeStampedModel

class SystemSetting(TimeStampedModel):
    key = models.CharField(max_length=120, unique=True)
    value = models.TextField()

class StatisticCache(TimeStampedModel):
    type = models.CharField(max_length=60)
    payload = models.JSONField(default=dict)
    generated_at = models.DateTimeField(auto_now_add=True)

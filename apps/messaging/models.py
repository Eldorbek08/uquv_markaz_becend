from django.db import models
from apps.core.models import TimeStampedModel

class SmsTemplate(TimeStampedModel):
    code = models.CharField(max_length=50, unique=True)
    text = models.TextField()  # use {name}, {date} placeholders

class SmsLog(TimeStampedModel):
    recipient_phone = models.CharField(max_length=20)
    message = models.TextField()
    status = models.CharField(max_length=20, default='queued')
    provider_id = models.CharField(max_length=120, blank=True)
    sent_at = models.DateTimeField(null=True, blank=True)

class Broadcast(TimeStampedModel):
    audience_type = models.CharField(max_length=30, default='students')
    content = models.TextField()
    created_by = models.ForeignKey('accounts.User', on_delete=models.SET_NULL, null=True)
    scheduled_for = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=20, default='draft')

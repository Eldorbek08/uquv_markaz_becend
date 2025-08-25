from django.contrib import admin
from .models import SmsTemplate, SmsLog, Broadcast
admin.site.register(SmsTemplate)
admin.site.register(SmsLog)
admin.site.register(Broadcast)

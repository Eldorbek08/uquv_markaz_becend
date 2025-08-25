from django.contrib import admin
from .models import SystemSetting, StatisticCache
admin.site.register(SystemSetting)
admin.site.register(StatisticCache)

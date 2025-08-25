from rest_framework import serializers
from .models import SystemSetting, StatisticCache

class SystemSettingSerializer(serializers.ModelSerializer):
    class Meta:
        model = SystemSetting
        fields = "__all__"

class StatisticCacheSerializer(serializers.ModelSerializer):
    class Meta:
        model = StatisticCache
        fields = "__all__"

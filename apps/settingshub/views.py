from rest_framework import viewsets, permissions
from .models import SystemSetting, StatisticCache
from .serializers import SystemSettingSerializer, StatisticCacheSerializer

class SystemSettingViewSet(viewsets.ModelViewSet):
    queryset = SystemSetting.objects.all()
    serializer_class = SystemSettingSerializer
    permission_classes = [permissions.IsAuthenticated]

class StatisticCacheViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = StatisticCache.objects.all()
    serializer_class = StatisticCacheSerializer
    permission_classes = [permissions.IsAuthenticated]

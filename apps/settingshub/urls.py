from rest_framework.routers import DefaultRouter
from .views import SystemSettingViewSet, StatisticCacheViewSet

router = DefaultRouter()
router.register(r'settings', SystemSettingViewSet, basename='systemsetting')
router.register(r'stats', StatisticCacheViewSet, basename='statisticcache')
urlpatterns = router.urls

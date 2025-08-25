from rest_framework.routers import DefaultRouter
from .views import SmsTemplateViewSet, SmsLogViewSet, BroadcastViewSet

router = DefaultRouter()
router.register(r'templates', SmsTemplateViewSet, basename='smstemplate')
router.register(r'logs', SmsLogViewSet, basename='smslog')
router.register(r'broadcasts', BroadcastViewSet, basename='broadcast')
urlpatterns = router.urls

from rest_framework.routers import DefaultRouter
from .views import AttendanceSessionViewSet

router = DefaultRouter()
router.register(r'sessions', AttendanceSessionViewSet, basename='attendancesession')
urlpatterns = router.urls

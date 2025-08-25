from rest_framework.routers import DefaultRouter
from .views import GroupViewSet, GroupStudentViewSet

router = DefaultRouter()
router.register(r'', GroupViewSet, basename='group')
router.register(r'members', GroupStudentViewSet, basename='groupstudent')
urlpatterns = router.urls

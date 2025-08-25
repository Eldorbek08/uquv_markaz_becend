from rest_framework.routers import DefaultRouter
from .views import RoomViewSet, RoomBookingViewSet

router = DefaultRouter()
router.register(r'room', RoomViewSet, basename='room')
router.register(r'booking', RoomBookingViewSet, basename='roombooking')
urlpatterns = router.urls

from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import UserViewSet, AuthTokenView, AuthRefreshView

router = DefaultRouter()
router.register(r'users', UserViewSet, basename='user')

urlpatterns = [
    path('token/', AuthTokenView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', AuthRefreshView.as_view(), name='token_refresh'),
    path('', include(router.urls)),
]

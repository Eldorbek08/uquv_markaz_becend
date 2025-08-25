from django.contrib import admin
from django.urls import path, include, re_path
from rest_framework import permissions, routers
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

schema_view = get_schema_view(
    openapi.Info(
        title="Snippets API",
        default_version='v1',
        description="Test description",
        terms_of_service="https://www.google.com/policies/terms/",
        contact=openapi.Contact(email="contact@snippets.local"),
        license=openapi.License(name="BSD License"),
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

# Router (agar app'laringizda viewset bo'lsa avtomatik chiqadi)
router = routers.DefaultRouter()

urlpatterns = [
    path('admin/', admin.site.urls),

    # API Root (DRF default root page)
    path('api/', include(router.urls)),
    path('api/auth/', include('apps.accounts.urls')),
    # Project app urls
    path('api/auth/', include('apps.accounts.urls')),
    path('api/courses/', include('apps.courses.urls')),
    path('api/rooms/', include('apps.rooms.urls')),
    path('api/groups/', include('apps.groups.urls')),
    path('api/attendance/', include('apps.attendance.urls')),
    path('api/exams/', include('apps.exams.urls')),
    path('api/messaging/', include('apps.messaging.urls')),
    path('api/tasks/', include('apps.tasks.urls')),
    path('api/settingshub/', include('apps.settingshub.urls')),
    path('api/payments/', include('apps.payments.urls')),

    # Swagger & Redoc
    re_path(r'^swagger(?P<format>\.json|\.yaml)$',
            schema_view.without_ui(cache_timeout=0), name='schema-json'),
    path('', schema_view.with_ui('swagger', cache_timeout=0),
         name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0),
         name='schema-redoc'),
]

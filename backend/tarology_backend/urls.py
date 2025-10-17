# tarology_backend/urls.py
from django.contrib import admin
from django.urls import path, include
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

# Swagger
schema_view = get_schema_view(
   openapi.Info(
      title="Tarology API",
      default_version='v1',
      description="API для работы с пользователем, тарологами, вопросами и заказами",
   ),
   public=True,
   permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    # Админка
    path('admin/', admin.site.urls),

    # Users
    path('api/users/', include('users.urls')),

    # Tarot
    path('api/tarot/', include('tarot.urls')),

    # Orders / Payments
    path('api/orders/', include('orders.urls')),

    # Swagger UI
    path('swagger.json/', schema_view.without_ui(cache_timeout=0), name='schema-json'),
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
]

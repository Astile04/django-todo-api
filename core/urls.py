from django.contrib import admin
from django.urls import path, include

# 1. You MUST include these imports at the top
from rest_framework_simplejwt.views import TokenObtainPairView,TokenRefreshView


urlpatterns = [
    path('admin/', admin.site.urls),
    
    # 2. Project-wide Authentication Endpoints
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # 3. App-specific Endpoints
    path('api/', include('todos.urls')),
]
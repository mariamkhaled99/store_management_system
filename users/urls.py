from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView

from .views import (
    EmailTokenObtainPairView,
    RegisterView,
)

app_name = "users"

urlpatterns = [
    path("login", EmailTokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("refresh", TokenRefreshView.as_view(), name="token_refresh"),
    path("signup", RegisterView.as_view(), name="register"),
]

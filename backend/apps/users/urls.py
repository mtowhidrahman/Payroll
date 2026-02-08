from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from .views import LoginView, current_user

app_name = 'users'

urlpatterns = [
    path('login/', LoginView.as_view(), name='login'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('me/', current_user, name='current_user'),
]

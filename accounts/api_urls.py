from django.urls import path
from . import api_views

app_name = 'accounts_api'

urlpatterns = [
    # Аутентификация
    path('register/', api_views.UserRegistrationView.as_view(), name='register'),
    path('login/', api_views.login_view, name='login'),
    path('logout/', api_views.logout_view, name='logout'),
    
    # Профиль пользователя
    path('profile/', api_views.UserProfileView.as_view(), name='profile'),
    path('profile/update/', api_views.UserUpdateView.as_view(), name='profile_update'),
    path('change-password/', api_views.change_password_view, name='change_password'),
    path('me/', api_views.user_info_view, name='user_info'),
]

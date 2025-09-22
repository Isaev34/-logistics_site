from django.urls import path, include
from rest_framework.routers import DefaultRouter

# API URL patterns
urlpatterns = [
    path('auth/', include('accounts.api_urls')),
    path('orders/', include('orders.api_urls')),
]

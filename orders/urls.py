from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('orders/create/', views.order_create_view, name='order_create'),
    path('orders/', views.order_list_view, name='order_list'),
    path('orders/<int:order_id>/', views.order_detail_view, name='order_detail'),
    path('logistics/orders/', views.admin_order_list_view, name='admin_order_list'),
    path('logistics/orders/<int:order_id>/', views.admin_order_detail_view, name='admin_order_detail'),
]

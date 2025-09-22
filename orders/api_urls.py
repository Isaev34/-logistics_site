from django.urls import path
from . import api_views

app_name = 'orders_api'

urlpatterns = [
    # Заказы
    path('', api_views.OrderListCreateView.as_view(), name='order_list_create'),
    path('my/', api_views.my_orders_view, name='my_orders'),
    path('<int:pk>/', api_views.OrderDetailView.as_view(), name='order_detail'),
    path('<int:pk>/update-status/', api_views.update_order_status_view, name='update_order_status'),
    
    # Административные функции
    path('admin/all/', api_views.AdminOrderListView.as_view(), name='admin_order_list'),
    path('statistics/', api_views.order_statistics_view, name='order_statistics'),
]

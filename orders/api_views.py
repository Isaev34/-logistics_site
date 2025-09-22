from rest_framework import generics, status, filters
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q
from .models import Order
from .serializers import (
    OrderSerializer, 
    OrderCreateSerializer, 
    OrderUpdateSerializer, 
    OrderListSerializer
)
from accounts.serializers import UserSerializer


class OrderListCreateView(generics.ListCreateAPIView):
    """API для получения списка заказов и создания нового заказа"""
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status']
    search_fields = ['sender_name', 'recipient_name', 'pickup_address', 'delivery_address']
    ordering_fields = ['created_at', 'updated_at', 'cargo_weight']
    ordering = ['-created_at']
    
    def get_serializer_class(self):
        if self.request.method == 'POST':
            return OrderCreateSerializer
        return OrderListSerializer
    
    def get_queryset(self):
        user = self.request.user
        if user.is_admin():
            # Администраторы видят все заказы
            return Order.objects.all()
        else:
            # Клиенты видят только свои заказы
            return Order.objects.filter(client=user)


class OrderDetailView(generics.RetrieveUpdateDestroyAPIView):
    """API для получения, обновления и удаления конкретного заказа"""
    permission_classes = [IsAuthenticated]
    
    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return OrderUpdateSerializer
        return OrderSerializer
    
    def get_queryset(self):
        user = self.request.user
        if user.is_admin():
            return Order.objects.all()
        else:
            return Order.objects.filter(client=user)
    
    def update(self, request, *args, **kwargs):
        # Только администраторы могут обновлять заказы
        if not request.user.is_admin():
            return Response(
                {'error': 'Недостаточно прав для обновления заказа'}, 
                status=status.HTTP_403_FORBIDDEN
            )
        return super().update(request, *args, **kwargs)
    
    def destroy(self, request, *args, **kwargs):
        # Только администраторы могут удалять заказы
        if not request.user.is_admin():
            return Response(
                {'error': 'Недостаточно прав для удаления заказа'}, 
                status=status.HTTP_403_FORBIDDEN
            )
        return super().destroy(request, *args, **kwargs)


class AdminOrderListView(generics.ListAPIView):
    """API для администраторов - полный список заказов с фильтрацией"""
    serializer_class = OrderSerializer
    permission_classes = [IsAdminUser]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'client']
    search_fields = ['sender_name', 'recipient_name', 'pickup_address', 'delivery_address']
    ordering_fields = ['created_at', 'updated_at', 'cargo_weight']
    ordering = ['-created_at']
    
    def get_queryset(self):
        return Order.objects.all()


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def order_statistics_view(request):
    """API для получения статистики по заказам"""
    user = request.user
    
    if user.is_admin():
        # Статистика для администратора
        total_orders = Order.objects.count()
        orders_by_status = {}
        for status_code, status_name in Order.STATUS_CHOICES:
            count = Order.objects.filter(status=status_code).count()
            orders_by_status[status_name] = count
        
        return Response({
            'total_orders': total_orders,
            'orders_by_status': orders_by_status
        })
    else:
        # Статистика для клиента
        user_orders = Order.objects.filter(client=user)
        total_orders = user_orders.count()
        orders_by_status = {}
        for status_code, status_name in Order.STATUS_CHOICES:
            count = user_orders.filter(status=status_code).count()
            orders_by_status[status_name] = count
        
        return Response({
            'total_orders': total_orders,
            'orders_by_status': orders_by_status
        })


@api_view(['PATCH'])
@permission_classes([IsAdminUser])
def update_order_status_view(request, pk):
    """API для обновления статуса заказа (только для администраторов)"""
    try:
        order = Order.objects.get(pk=pk)
    except Order.DoesNotExist:
        return Response(
            {'error': 'Заказ не найден'}, 
            status=status.HTTP_404_NOT_FOUND
        )
    
    new_status = request.data.get('status')
    if not new_status:
        return Response(
            {'error': 'Не указан новый статус'}, 
            status=status.HTTP_400_BAD_REQUEST
        )
    
    if new_status not in [choice[0] for choice in Order.STATUS_CHOICES]:
        return Response(
            {'error': 'Неверный статус'}, 
            status=status.HTTP_400_BAD_REQUEST
        )
    
    order.status = new_status
    order.save()
    
    return Response({
        'message': 'Статус заказа обновлен',
        'order': OrderSerializer(order).data
    })


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def my_orders_view(request):
    """API для получения заказов текущего пользователя"""
    orders = Order.objects.filter(client=request.user).order_by('-created_at')
    serializer = OrderListSerializer(orders, many=True)
    return Response(serializer.data)

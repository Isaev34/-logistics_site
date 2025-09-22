from rest_framework import serializers
from .models import Order
from accounts.serializers import UserSerializer


class OrderSerializer(serializers.ModelSerializer):
    """Сериализатор для заказов"""
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    status_display_class = serializers.CharField(source='get_status_display_class', read_only=True)
    client_info = UserSerializer(source='client', read_only=True)
    
    class Meta:
        model = Order
        fields = (
            'id', 'sender_name', 'sender_phone', 'recipient_name', 'recipient_phone',
            'pickup_address', 'delivery_address', 'cargo_weight', 'cargo_description',
            'status', 'status_display', 'status_display_class', 'created_at', 'updated_at',
            'client', 'client_info'
        )
        read_only_fields = ('id', 'created_at', 'updated_at', 'client')
    
    def create(self, validated_data):
        # Автоматически устанавливаем клиента из запроса
        validated_data['client'] = self.context['request'].user
        return super().create(validated_data)


class OrderCreateSerializer(serializers.ModelSerializer):
    """Сериализатор для создания заказа (без client поля)"""
    
    class Meta:
        model = Order
        fields = (
            'sender_name', 'sender_phone', 'recipient_name', 'recipient_phone',
            'pickup_address', 'delivery_address', 'cargo_weight', 'cargo_description'
        )
    
    def create(self, validated_data):
        validated_data['client'] = self.context['request'].user
        return super().create(validated_data)


class OrderUpdateSerializer(serializers.ModelSerializer):
    """Сериализатор для обновления заказа (только статус для админов)"""
    
    class Meta:
        model = Order
        fields = ('status',)
    
    def validate_status(self, value):
        # Проверяем, что пользователь является администратором
        if not self.context['request'].user.is_admin():
            raise serializers.ValidationError("Только администраторы могут изменять статус заказа")
        return value


class OrderListSerializer(serializers.ModelSerializer):
    """Упрощенный сериализатор для списка заказов"""
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    status_display_class = serializers.CharField(source='get_status_display_class', read_only=True)
    
    class Meta:
        model = Order
        fields = (
            'id', 'sender_name', 'recipient_name', 'pickup_address', 'delivery_address',
            'cargo_weight', 'status', 'status_display', 'status_display_class',
            'created_at', 'updated_at'
        )

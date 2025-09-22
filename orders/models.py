from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class Order(models.Model):
    """Модель заявки на доставку"""
    
    STATUS_CHOICES = [
        ('accepted', 'Принята'),
        ('processing', 'В обработке'),
        ('in_transit', 'В пути'),
        ('delivered', 'Доставлена'),
    ]
    
    # Информация об отправителе
    sender_name = models.CharField(
        max_length=100,
        verbose_name='Имя отправителя'
    )
    sender_phone = models.CharField(
        max_length=20,
        verbose_name='Телефон отправителя'
    )
    
    # Информация о получателе
    recipient_name = models.CharField(
        max_length=100,
        verbose_name='Имя получателя'
    )
    recipient_phone = models.CharField(
        max_length=20,
        verbose_name='Телефон получателя'
    )
    
    # Адреса
    pickup_address = models.TextField(
        verbose_name='Адрес отправки'
    )
    delivery_address = models.TextField(
        verbose_name='Адрес доставки'
    )
    
    # Информация о грузе
    cargo_weight = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        verbose_name='Вес груза (кг)'
    )
    cargo_description = models.TextField(
        verbose_name='Описание груза'
    )
    
    # Статус и даты
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='accepted',
        verbose_name='Статус'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Дата обновления'
    )
    
    # Связь с пользователем (клиентом)
    client = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='orders',
        verbose_name='Клиент'
    )
    
    class Meta:
        verbose_name = 'Заявка'
        verbose_name_plural = 'Заявки'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Заявка #{self.id} - {self.sender_name} → {self.recipient_name}"
    
    def get_status_display_class(self):
        """Возвращает CSS класс для отображения статуса"""
        status_classes = {
            'accepted': 'primary',
            'processing': 'warning',
            'in_transit': 'info',
            'delivered': 'success',
        }
        return status_classes.get(self.status, 'secondary')
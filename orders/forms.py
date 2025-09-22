from django import forms
from .models import Order


class OrderForm(forms.ModelForm):
    """Форма создания заявки"""
    
    class Meta:
        model = Order
        fields = [
            'sender_name', 'sender_phone',
            'recipient_name', 'recipient_phone',
            'pickup_address', 'delivery_address',
            'cargo_weight', 'cargo_description'
        ]
        widgets = {
            'sender_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Введите имя отправителя'
            }),
            'sender_phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Введите телефон отправителя'
            }),
            'recipient_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Введите имя получателя'
            }),
            'recipient_phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Введите телефон получателя'
            }),
            'pickup_address': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Введите адрес отправки'
            }),
            'delivery_address': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Введите адрес доставки'
            }),
            'cargo_weight': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Введите вес в кг',
                'step': '0.01'
            }),
            'cargo_description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Опишите груз'
            }),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Добавляем лейблы
        self.fields['sender_name'].label = 'Имя отправителя'
        self.fields['sender_phone'].label = 'Телефон отправителя'
        self.fields['recipient_name'].label = 'Имя получателя'
        self.fields['recipient_phone'].label = 'Телефон получателя'
        self.fields['pickup_address'].label = 'Адрес отправки'
        self.fields['delivery_address'].label = 'Адрес доставки'
        self.fields['cargo_weight'].label = 'Вес груза (кг)'
        self.fields['cargo_description'].label = 'Описание груза'


class OrderStatusUpdateForm(forms.ModelForm):
    """Форма обновления статуса заявки (для администраторов)"""
    
    class Meta:
        model = Order
        fields = ['status']
        widgets = {
            'status': forms.Select(attrs={'class': 'form-control'})
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['status'].label = 'Статус заявки'


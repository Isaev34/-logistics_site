from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from accounts.decorators import admin_required
from .models import Order
from .forms import OrderForm, OrderStatusUpdateForm


def home_view(request):
    """Главная страница"""
    context = {}
    
    if request.user.is_authenticated:
        # Подсчитываем статистику для авторизованного пользователя
        user_orders = request.user.orders.all()
        context.update({
            'delivered_count': user_orders.filter(status='delivered').count(),
            'processing_count': user_orders.filter(status='processing').count(),
            'in_transit_count': user_orders.filter(status='in_transit').count(),
        })
    
    return render(request, 'orders/home.html', context)


@login_required
def order_create_view(request):
    """Создание новой заявки"""
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.client = request.user
            order.save()
            messages.success(request, 'Заявка успешно создана!')
            return redirect('order_list')
    else:
        form = OrderForm()
    
    return render(request, 'orders/order_create.html', {'form': form})


@login_required
def order_list_view(request):
    """Список заявок пользователя"""
    orders = Order.objects.filter(client=request.user).order_by('-created_at')
    
    # Пагинация
    paginator = Paginator(orders, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'orders/order_list.html', {
        'page_obj': page_obj,
        'orders': page_obj
    })


@login_required
def order_detail_view(request, order_id):
    """Детали заявки"""
    order = get_object_or_404(Order, id=order_id, client=request.user)
    return render(request, 'orders/order_detail.html', {'order': order})


@admin_required
def admin_order_list_view(request):
    """Список всех заявок для администраторов"""
    
    orders = Order.objects.all().order_by('-created_at')
    
    # Поиск
    search_query = request.GET.get('search')
    if search_query:
        orders = orders.filter(
            Q(sender_name__icontains=search_query) |
            Q(recipient_name__icontains=search_query) |
            Q(pickup_address__icontains=search_query) |
            Q(delivery_address__icontains=search_query)
        )
    
    # Фильтр по статусу
    status_filter = request.GET.get('status')
    if status_filter:
        orders = orders.filter(status=status_filter)
    
    # Пагинация
    paginator = Paginator(orders, 15)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'orders/admin_order_list.html', {
        'page_obj': page_obj,
        'orders': page_obj,
        'search_query': search_query,
        'status_filter': status_filter,
        'status_choices': Order.STATUS_CHOICES
    })


@admin_required
def admin_order_detail_view(request, order_id):
    """Детали заявки для администратора"""
    
    order = get_object_or_404(Order, id=order_id)
    
    if request.method == 'POST':
        form = OrderStatusUpdateForm(request.POST, instance=order)
        if form.is_valid():
            form.save()
            messages.success(request, 'Статус заявки обновлен!')
            return redirect('admin_order_detail', order_id=order.id)
    else:
        form = OrderStatusUpdateForm(instance=order)
    
    return render(request, 'orders/admin_order_detail.html', {
        'order': order,
        'form': form
    })
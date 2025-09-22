from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.views import LoginView
from django.urls import reverse_lazy
from .forms import CustomUserCreationForm, UserUpdateForm


class CustomLoginView(LoginView):
    """Кастомный view для входа"""
    template_name = 'accounts/login.html'
    redirect_authenticated_user = True
    
    def get_success_url(self):
        return reverse_lazy('home')


def register_view(request):
    """Регистрация пользователя"""
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Регистрация прошла успешно!')
            return redirect('home')
    else:
        form = CustomUserCreationForm()
    
    return render(request, 'accounts/register.html', {'form': form})


def logout_view(request):
    """Выход из системы"""
    logout(request)
    messages.info(request, 'Вы вышли из системы.')
    return redirect('home')


@login_required
def profile_view(request):
    """Профиль пользователя"""
    if request.method == 'POST':
        form = UserUpdateForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Профиль обновлен!')
            return redirect('profile')
    else:
        form = UserUpdateForm(instance=request.user)
    
    # Подсчитываем статистику для пользователя
    user_orders = request.user.orders.all()
    context = {
        'form': form,
        'delivered_count': user_orders.filter(status='delivered').count(),
        'processing_count': user_orders.filter(status='processing').count(),
        'in_transit_count': user_orders.filter(status='in_transit').count(),
    }
    
    return render(request, 'accounts/profile.html', context)
from django.shortcuts import redirect
from django.contrib import messages
from functools import wraps


def admin_required(view_func):
    """Декоратор для проверки прав администратора"""
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.error(request, 'Необходимо войти в систему.')
            return redirect('login')
        
        if not request.user.is_admin():
            messages.error(request, 'У вас нет прав для просмотра этой страницы.')
            return redirect('home')
        
        return view_func(request, *args, **kwargs)
    return wrapper




# employees/views.py

from django.views.generic import ListView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Employee, EmployeePhoto

class HomePageView(ListView):
    """
    Представление для главной страницы.
    Отображает список сотрудников.
    """
    model = Employee
    template_name = 'employees/index.html' # Шаблон для главной страницы
    context_object_name = 'employees'

    # Опционально: можно настроить сортировку, фильтрацию и т.д.
    # queryset = Employee.objects.all().order_by('user__first_name') # Пример сортировки

class EmployeeListView(ListView):
    """
    Представление для страницы списка сотрудников.
    Отображает список сотрудников.
    """
    model = Employee
    template_name = 'employees/list.html' # Шаблон для списка
    context_object_name = 'employees'

class EmployeeDetailView(LoginRequiredMixin, DetailView):
    """
    Представление для страницы подробной информации о сотруднике.
    Требует аутентификации пользователя.
    """
    model = Employee
    template_name = 'employees/detail.html' # Шаблон для деталей
    context_object_name = 'employee'
    login_url = '/login/' # URL для перенаправления, если пользователь не авторизован
    redirect_field_name = 'next' # Поле для хранения URL, на который нужно вернуться после логина
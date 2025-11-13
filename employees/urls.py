# employees/urls.py

from django.urls import path
from . import views

app_name = 'employees' # Пространство имен приложения

urlpatterns = [
    path('', views.HomePageView.as_view(), name='home'), # Главная страница
    path('employees/', views.EmployeeListView.as_view(), name='employee_list'), # Список сотрудников
    path('employee/<int:pk>/', views.EmployeeDetailView.as_view(), name='employee_detail'), # Детали сотрудника
]
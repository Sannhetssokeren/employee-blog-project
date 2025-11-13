# myproject/urls.py

from django.contrib import admin
from django.urls import path, include
from django.conf import settings # Импортируем настройки для MEDIA
from django.conf.urls.static import static # Импортируем статик для MEDIA

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('employees.urls')), # Подключаем URL-ы из приложения employees
    # Добавляем URL для медиафайлов (важно для разработки)
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
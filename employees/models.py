# employees/models.py

from django.db import models
from django.contrib.auth.models import User
from django.conf import settings
import os

def employee_photo_upload_path(instance, filename):
    """
    Генерирует путь для загрузки фото сотрудника.
    Файлы будут сохраняться в MEDIA_ROOT/employees_photos/user_<id>/filename
    """
    return os.path.join('employees_photos', f'user_{instance.employee.user.id}', filename)

class Skill(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Название навыка")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Навык"
        verbose_name_plural = "Навыки"

class EmployeeSkill(models.Model):
    employee = models.ForeignKey('Employee', on_delete=models.CASCADE, verbose_name="Сотрудник")
    skill = models.ForeignKey(Skill, on_delete=models.CASCADE, verbose_name="Навык")
    proficiency_level = models.IntegerField(
        choices=[(i, i) for i in range(1, 11)],
        verbose_name="Уровень освоения навыка"
    )

    def __str__(self):
        return f"{self.employee.get_full_name()} - {self.skill.name} ({self.proficiency_level})"

    class Meta:
        verbose_name = "Навык сотрудника"
        verbose_name_plural = "Навыки сотрудников"
        unique_together = ('employee', 'skill')

class Employee(models.Model):
    GENDER_CHOICES = [
        ('M', 'Мужской'),
        ('F', 'Женский'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, verbose_name="Пользователь")
    patronymic = models.CharField(max_length=100, blank=True, null=True, verbose_name="Отчество")
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, verbose_name="Пол")
    skills = models.ManyToManyField(Skill, through=EmployeeSkill, verbose_name="Навыки")
    description = models.TextField(blank=True, null=True, verbose_name="Описание")

    def get_full_name(self):
        full_name_parts = [self.user.first_name, self.patronymic, self.user.last_name]
        return " ".join(part for part in full_name_parts if part)

    def __str__(self):
        full_name = self.get_full_name()
        return full_name if full_name else self.user.username

    class Meta:
        verbose_name = "Сотрудник"
        verbose_name_plural = "Сотрудники"

class EmployeePhoto(models.Model):
    employee = models.ForeignKey(Employee, related_name='photos', on_delete=models.CASCADE, verbose_name="Сотрудник")
    photo = models.ImageField(upload_to=employee_photo_upload_path, verbose_name="Фото")
    order = models.PositiveIntegerField(verbose_name="Порядковый номер", help_text="Номер для сортировки фото.")

    def delete(self, *args, **kwargs):
        """
        Удаляет файл с диска при удалении объекта из базы данных.
        """
        if self.photo:
            if os.path.isfile(self.photo.path):
                os.remove(self.photo.path)
        super().delete(*args, **kwargs)

    def __str__(self):
        return f"Фото {self.order} для {self.employee.get_full_name()}"

    class Meta:
        verbose_name = "Фото сотрудника"
        verbose_name_plural = "Фото сотрудников"
        # Сортировка по полю 'order' по умолчанию при запросах к модели Employee.photos
        ordering = ['order']
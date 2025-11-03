from django.db import models

# Create your models here.
from django.db import models

class Settings(models.Model):
    name_site = models.CharField(max_length=255, verbose_name="Название сайта")
    description_site = models.TextField(verbose_name="Описание сайта")
    logo_site = models.ImageField(upload_to='logos/', verbose_name="Логотип сайта")
    number_site = models.CharField(max_length=50, verbose_name="Телефон")
    email_site = models.EmailField(verbose_name="Электронная почта")
    locate = models.CharField(max_length=255, verbose_name="Адрес (местоположение)")

    class Meta:
        verbose_name = "Настройка сайта"
        verbose_name_plural = "Настройки сайта"

    def __str__(self):
        return self.name_site

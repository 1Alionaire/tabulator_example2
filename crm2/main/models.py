from django.db import models


class Client(models.Model):
    name = models.CharField("Имя", max_length=200)
    email = models.EmailField("Email", blank=True)
    phone = models.CharField("Телефон", max_length=50, blank=True)
    company = models.CharField("Компания", max_length=200, blank=True)
    status = models.CharField("Статус", max_length=50, default="Новый")
    is_active = models.BooleanField("Активен", default=True)
    rating = models.IntegerField("Рейтинг", default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Клиент"
        verbose_name_plural = "Клиенты"

    def __str__(self):
        return self.name

from django.db import models

class InfoSource(models.Model):
    name = models.CharField(max_length=100, unique=True, help_text="Назва джерела (наприклад, 'Facebook', 'Company Registry')")
    url = models.URLField(max_length=255, blank=True, null=True, help_text="Основна URL-адреса джерела")
    description = models.TextField(blank=True, help_text="Короткий опис джерела")

    class Meta:
        verbose_name = "Джерело інформації"
        verbose_name_plural = "Джерела інформації"

    def __str__(self):
        return self.name

class Target(models.Model):
    name = models.CharField(max_length=255, help_text="Ім'я або назва цілі")
    description = models.TextField(blank=True, help_text="Детальний опис цілі")
    sources = models.ManyToManyField(InfoSource, related_name="targets", blank=True, verbose_name="Джерела")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Створено")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Оновлено")
    
    class Meta:
        verbose_name = "Ціль"
        verbose_name_plural = "Цілі"
        ordering = ['-created_at']

    def __str__(self):
        return self.name
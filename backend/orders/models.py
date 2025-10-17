from django.db import models
from django.conf import settings

class Order(models.Model):
    STATUS_CHOICES = [
        ("pending", "Ожидается"),
        ("paid", "Оплачен"),
        ("cancelled", "Отменён"),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    questions_count = models.IntegerField(default=0)  # сколько вопросов добавлено в пакет
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="pending")
    payment_id = models.CharField(max_length=255, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Order #{self.id} by {self.user.username} - {self.status}"

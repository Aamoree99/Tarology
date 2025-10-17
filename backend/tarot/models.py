from django.db import models
from django.conf import settings


class Tarologist(models.Model):
    LEVEL_CHOICES = [
        ("junior", "Новичок"),
        ("middle", "Опытный"),
        ("senior", "Мастер"),
    ]

    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    avg_response_minutes = models.IntegerField(default=10)
    level = models.CharField(max_length=10, choices=LEVEL_CHOICES, default="junior")

    def __str__(self):
        return f"{self.name} ({self.get_level_display()})"

    @property
    def likes(self):
        return self.reviews.filter(is_positive=True).count()

    @property
    def dislikes(self):
        return self.reviews.filter(is_positive=False).count()

    @property
    def rating(self):
        total = self.reviews.count()
        if total == 0:
            return None
        return round(self.likes / total * 5, 1)  # рейтинг в шкале 0–5


class Review(models.Model):
    tarologist = models.ForeignKey(
        Tarologist, on_delete=models.CASCADE, related_name="reviews"
    )
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    is_positive = models.BooleanField()  # True = нравится, False = не нравится
    text = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["tarologist", "user"], name="unique_tarologist_review"
            )
        ]

    def __str__(self):
        return f"Review by {self.user.username} on {self.tarologist.name}"


class Topic(models.Model):
    name = models.CharField(max_length=100, unique=True)
    price = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.name} ({self.price}₽)"

class Question(models.Model):
    STATUS_CHOICES = [
        ("pending", "Ожидается"),
        ("ready", "Готово"),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="questions")
    tarologist = models.ForeignKey("Tarologist", on_delete=models.CASCADE, related_name="questions")
    topic = models.ForeignKey("Topic", on_delete=models.SET_NULL, null=True)

    question_text = models.TextField()
    answer_text = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="pending")
    created_at = models.DateTimeField(auto_now_add=True)
    ready_at = models.DateTimeField(null=True, blank=True)

    instruction = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Question #{self.id} by {self.user.username}"
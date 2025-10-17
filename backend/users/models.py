from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    balance = models.IntegerField(default=0)
    free_questions = models.IntegerField(default=0)

    birth_date = models.DateField(null=True, blank=True)
    birth_time = models.TimeField(null=True, blank=True)
    birth_place = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return f"{self.username} ({self.first_name} {self.last_name})"

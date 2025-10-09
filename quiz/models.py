from django.db import models
from django.contrib.auth.models import User

# Create your models here.


class UserScore(models.Model):
    user = models.OneToOneField(User , on_delete=models.CASCADE)
    highest_score = models.IntegerField(default=0)


    def __str__(self):
        return f"{self.user.username} - {self.highest_score}"
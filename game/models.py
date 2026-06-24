from django.db import models
from django.contrib.auth.models import User


class Player(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    score = models.IntegerField(default=0)
    level = models.IntegerField(default=1)
    badge = models.CharField(max_length=100, default="Beginner")
    avatar = models.CharField(max_length=10, default="🕵️")

    challenge1_done = models.BooleanField(default=False)
    challenge2_done = models.BooleanField(default=False)
    challenge3_done = models.BooleanField(default=False)
    challenge4_done = models.BooleanField(default=False)
    challenge5_done = models.BooleanField(default=False)
    challenge6_done = models.BooleanField(default=False)
    challenge7_done = models.BooleanField(default=False)
    challenge8_done = models.BooleanField(default=False)
    challenge9_done = models.BooleanField(default=False)
    challenge10_done = models.BooleanField(default=False)
    challenge11_done = models.BooleanField(default=False)
    challenge12_done = models.BooleanField(default=False)
    challenge13_done = models.BooleanField(default=False)
    challenge14_done = models.BooleanField(default=False)
    challenge15_done = models.BooleanField(default=False)

    finalboss_done = models.BooleanField(default=False)

    def __str__(self):
        return self.user.username
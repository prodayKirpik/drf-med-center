from django.db import models

from users.models import User


class Doctors(models.Model):
    name = models.CharField(max_length=100)


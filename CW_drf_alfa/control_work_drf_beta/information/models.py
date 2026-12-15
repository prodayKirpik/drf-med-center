from django.db import models
from django.conf import settings

class Information(models.Model):
    admin = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    content = models.TextField(max_length=1000)
    date = models.DateField(auto_now_add=True)

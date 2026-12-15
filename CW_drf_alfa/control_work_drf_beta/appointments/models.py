from django.db import models

from doctors.models import Doctors
from users.models import User


class Appointments(models.Model):
    doctor = models.ForeignKey(Doctors, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateTimeField()
    date_time = models.DateTimeField(auto_now_add=True)

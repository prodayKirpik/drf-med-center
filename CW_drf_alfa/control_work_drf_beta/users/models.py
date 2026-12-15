from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    class Roles(models.TextChoices): # класс не обезателен
        Patient = 'patient'
        Doctor = 'doctor'
        admin = 'admin'
    role = models.CharField( # добавляем еще одно поле для Abstract user
        max_length=20,
        choices=Roles.choices, # class Roles был создал чтобы было легче читать
        default=Roles.Patient
    )
class Log(models.Model): # логирование всех действий пользователей
    class Actions(models.TextChoices):
        REGISTER = 'register'
        LOGIN = 'login'
        CREATE_APPOINTMENT = 'create_appointment'
        DELETE_APPOINTMENT = 'delete_appointment'
        ACCOUNT_CHANGE = 'account_change'

    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    action = models.CharField(choices=Actions.choices, max_length=30)
    time = models.DateTimeField(auto_now_add=True)
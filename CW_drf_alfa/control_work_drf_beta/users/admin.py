from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from doctors.models import Doctors
from users.models import User
from appointments.models import Appointments
from information.models import Information

admin.site.register(User, UserAdmin)
admin.site.register(Appointments)
admin.site.register(Doctors)
admin.site.register(Information)

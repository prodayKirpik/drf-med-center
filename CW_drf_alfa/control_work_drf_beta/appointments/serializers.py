from rest_framework import serializers

from doctors.models import Doctors
from .models import Appointments


class AppointmentsSerializer(serializers.ModelSerializer):
    doctor = serializers.PrimaryKeyRelatedField(queryset=Doctors.objects.all())

    class Meta:
        model = Appointments
        fields = ['id','doctor', 'date']

    def validate(self, data):
        if Appointments.objects.filter(doctor=data['doctor'], date=data['date']).exists():
            raise serializers.ValidationError('Appointment already exists')
        return data

class AppointmentsDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointments
        fields = '__all__'
from rest_framework import serializers
from .models import User
from django.contrib.auth import authenticate

# --------------------------------------- Register --------------------------------------------

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    class Meta:
        model = User
        fields = ('username', 'email', 'password') # эти поля есть в AbstractUser

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)

# --------------------------------------- Login --------------------------------------------

class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)
    def validate(self, data):
        user = authenticate(username=data['username'], password=data['password'])
        if user is None:
            raise serializers.ValidationError('Invalid credentials')
        return {'user': user} # сохраняет данные для последующей проверки с помощью serializer.validated_data

from rest_framework import serializers
from .models import Information

class InformationSerializer(serializers.ModelSerializer):
    admin_id = serializers.IntegerField(read_only=True)

    class Meta:
        model = Information
        fields = ['id', 'title', 'content', 'date', 'admin_id']
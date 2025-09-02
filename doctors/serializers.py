# doctors/serializers.py
from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Doctor

class UserSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']

class DoctorSerializer(serializers.ModelSerializer):
    user = UserSimpleSerializer(read_only=True)
    user_id = serializers.PrimaryKeyRelatedField(
        source='user', queryset=User.objects.all(), write_only=True
    )

    class Meta:
        model = Doctor
        fields = ['id', 'user', 'user_id', 'specialty', 'bio', 'created_at']
        read_only_fields = ['id', 'created_at']

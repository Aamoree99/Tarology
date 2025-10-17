# users/serializers.py
from rest_framework import serializers

class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)
    email = serializers.EmailField(required=False)
    name = serializers.CharField(required=False)
    birthDate = serializers.DateField(required=False)
    birthTime = serializers.TimeField(required=False)
    birthPlace = serializers.CharField(required=False)

class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

class UpdateProfileSerializer(serializers.Serializer):
    birth_date = serializers.DateField(required=False)
    birth_time = serializers.TimeField(required=False)
    birth_place = serializers.CharField(required=False, allow_blank=True)

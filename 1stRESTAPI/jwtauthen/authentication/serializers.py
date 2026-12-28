
from django.contrib.auth import get_user_model
from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password

User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, validator=[validate_password])
    password_2 = serializers.CharField(write_only=True, required=True)
    
    class Meta:
        model = User
        
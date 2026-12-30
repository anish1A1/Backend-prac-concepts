
from django.contrib.auth import get_user_model
from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password

User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, validators=[validate_password], style={'input_type': 'password'})
    password_2 = serializers.CharField(write_only=True, required=True, style={'input_type': 'password'})
    
    class Meta:
        model = User
        fields = ('email', 'password', 'password_2')
    
    def validate_email(self, value):
        email = value.strip().lower()
            
        if User.objects.filter(email=email).exists():
            raise serializers.ValidationError('A user with this email already exists!')
        return email

    def validate(self, attr):
        if attr['password'] != attr['password_2']:
            raise serializers.ValidationError({"password_2": "Password 2 did not match"})
        return attr
    
    def create(self, validated_data):
        
        validated_data.pop('password_2')
        return User.objects.create_user(**validated_data)
        # User.objects.create_user() instead of super().create(): Standard ModelSerializer.create() calls User.objects.create(), which stores the password as plain text and breaks login.
        # return super().create(validated_data)
        
        
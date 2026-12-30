import uuid
from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager

# Creating User manager because using only email and password without username

class CustomUserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError('The Email field is required!')
        email = self.normalize_email(email)
        extra_fields.setdefault('is_active', True)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user
    
    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)
        
        if extra_fields.get('is_staff') is not True:
            raise ValueError("Superuser must have is_staff=True")
        if extra_fields.get("is_superuser") is not True:
            raise ValueError("Superuser must have is_superuser=True.")
        
        return self.create_user(email, password, **extra_fields)


#Making email primary for authentication instead of username
class User(AbstractUser):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    email = models.EmailField(unique=True)
    username=None
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS=[]
    
    #REQUIRED_FIELDS = ['username']  #if you want to add username too but email primary   
    # We have to add username because username is still prompted by createsuperuser (since username is still on AbstractUser)
    # But it will not ask username it will only ask email and password
    
    objects = CustomUserManager()
    
    def __str__(self):
        return self.email
    

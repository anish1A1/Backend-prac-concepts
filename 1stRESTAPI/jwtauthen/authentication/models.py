import uuid
from django.db import models
from django.contrib.auth.models import AbstractUser




#Making email primary for authentication instead of username
class User(AbstractUser):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    email = models.EmailField(unique=True)
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']   
    # We have to add username because username is still prompted by createsuperuser (since username is still on AbstractUser)
    # But it will not ask username it will only ask email and password
    
    def __str__(self):
        return self.email
    

from django.db import models
from django.contrib.auth.models import AbstractUser

class Person(AbstractUser):
    
    # username = models.CharField(max_length=50, unique=True)
    # fullname = models.CharField(max_length=255, blank=True, null=True)
    # email = models.EmailField(max_length=100, unique=True)
    path = models.CharField(max_length=255) 
    # is_admin = models.BooleanField(default=False)
    password = models.CharField(max_length=50, blank=True, null=True)
    

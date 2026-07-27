from django.db import models
from django.contrib.auth.models import User

# class Person(AbstractUser):
    
#     # username = models.CharField(max_length=50, unique=True)
#     # fullname = models.CharField(max_length=255, blank=True, null=True)
#     # email = models.EmailField(max_length=100, unique=True)
#     path = models.CharField(max_length=255, null=True, blank=True) 
#     # is_admin = models.BooleanField(default=False)


class PathPerson(models.Model):
    userpath = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="path",
        null=True, blank=True
    )
    path = models.CharField(max_length=255, null=True, blank=True) 

class RolePerson(models.Model):
    userpath = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="role",
        null=True, blank=True
    )
    role = models.CharField(max_length=255, null=True, blank=True)

    
#     # username = models.CharField(max_length=50, unique=True)
#     # fullname = models.CharField(max_length=255, blank=True, null=True)
#     # email = models.EmailField(max_length=100, unique=True)
#     path = models.CharField(max_length=255, null=True, blank=True) 
#     # is_admin = models.BooleanField(default=False)



    # def save(self, *args, **kwargs):
        
    #     self.path = f'/{self.id}/'
    #     super().save(*args, **kwargs)

    
    
    

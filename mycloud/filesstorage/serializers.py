from rest_framework import serializers
from django.core.validators import RegexValidator

from .models import File



class PersonsSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = File
        fields = ['id','user', 'name', 'file', 'uploaded_at', 'size','comment','public_link','last_downloaded']

  

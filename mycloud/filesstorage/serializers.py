from rest_framework import serializers
from django.core.validators import RegexValidator

from .models import File



class FileSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = File
        fields = ['id','user', 'name', 'file', 'uploaded_at', 'size','comment','public_link','last_downloaded']


class FileUploadSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = File
        fields = [ 'name', 'file','size']  
   
    def validate_file(self,value):
        if value.size > 10 *1024 *1024:
            raise serializers.ValidationError("Файл слишком большой")
        return value

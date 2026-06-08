from rest_framework import serializers
from django.core.validators import RegexValidator

from .models import Person
from filesstorage.serializers import PersonsSerializer


# Создаем валидатор: только латиница и цифры
alphanumeric = RegexValidator(
    regex=r'^[a-zA-Z0-9]+$',
    message='Разрешены только латинские буквы и цифры.',
    code='invalid_alphanumeric'
)
# Создаем валидатор пароля
password_volidator = RegexValidator(
    regex=r'^(?=.*?[A-Z])(?=.*?[0-9])(?=.*?[#?!@$%^&*-]).{6,}$',
    message='Пароль должен содержать не менее 6 символов, минимум одна заглавная буква, одна цифра и один спецсимвол ',
    code='invalid_password_volidater'
)


class PersonsSerializer(serializers.ModelSerializer):
    username = serializers.CharField(
        validators=[alphanumeric],
        min_length=4,
        max_length=20
    )
    email = serializers.EmailField()
    password=serializers.CharField(
        validators =[password_volidator]  
    )
    files = PersonsSerializer(many=True, read_only=True)
    class Meta:
        model = Person
        fields = ['id','username', 'email', 'password', 'first_name', 'is_staff','files']

  

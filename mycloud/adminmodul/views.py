from venv import logger
from django.contrib.auth.models import User

from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework.generics import ListAPIView

from filesstorage.models import File
from filesstorage.serializers import FileSerializer
from .serializers import PersonsSerializer,PersonsFilesSerializer
from django.http import JsonResponse
from rest_framework.viewsets import ViewSet,ModelViewSet
from rest_framework import viewsets, mixins,permissions
 


# class PersonViewSet(mixins.ListModelMixin,mixins.CreateModelMixin,mixins.RetrieveModelMixin,viewsets.GenericViewSet):
#     queryset=Person.objects.all()
#     serializer_class=PersonsSerializer

class PersonViewSet(ModelViewSet):
    queryset=User.objects.all()
    serializer_class=PersonsSerializer
    def get_permissions(self):
        """
        Устанавливает различные права доступа в зависимости от действия (action).
        """
        if self.action == 'destroy' or self.action == 'update':
            # Доступно только аутентифицированным пользователям со статусом персонала (is_staff)
            permission_classes = [permissions.IsAdminUser]
        elif self.action == 'create':
            # Доступ разрешен всем пользователям 
            permission_classes = [permissions.AllowAny]

        else:
            # Для всех остальных действий (list retrieve) доступ разрешен аутентифицированным пользователям
            permission_classes = [permissions.IsAuthenticated]
            
        return [permission() for permission in permission_classes]

# Список файлов для конкретного пользователя

@api_view(['GET'])
#@permission_classes([IsAuthenticated])
def users_file_list(request, user_name):
    try:
    
        user = User.objects.filter(username = user_name)
        serializer = PersonsFilesSerializer(user, many=True)
        data = serializer.data
        if len(data[0]["files"])==0:
            return Response("Нет файлов")
        else: 
         return Response(data[0]["files"], status=200)

    except Exception as e:
        logger.error(f"Error fetching files: {str(e)}", exc_info=True)
        return Response({'error': 'Произошла ошибка при получении файлов.'}, status=500)

    
    # try:
    #     files = File.objects.filter(user=int(user_id))
    #     serializer = FileSerializer(files, many=True)
    #     return JsonResponse({'files': serializer.data}, status=200)

    # except Exception as e:
    #     logger.error(f"Error fetching files: {str(e)}", exc_info=True)
    #     return JsonResponse({'error': 'Произошла ошибка при получении файлов.'}, status=500)

    # def create(self, request, *args, **kwargs):
            
    #     # Вызов стандартного метода DRF
    #     response = super().create(request, *args, **kwargs)
        
    #     # Ваша кастомная логика ПОСЛЕ создания
    #     response.data['path'] = f"/{response.data['id']}/"
        
        
    #     return response
    








# def my_view(request):
#     data = {'name': 'Иван', 'age': 30}
#     return JsonResponse (data)


# # Регистрация пользователя

# def register_user(request):
#     data = {'username': 'Oleg', 'fullname': 'Oleg', 'email':'oleg@gmail.com',
#             'path':'/oleg/,'}
    
#     user = Person.objects.create(**data)
#     return JsonResponse ({'message': 'Пользователь успешно зарегистрирован.'},status=201)

# #Удаление пользователя
# def delete_user(request):
#      user = Person.objects.get(id=3)
#      user.delete()

    
#      return JsonResponse ({'message': 'Пользователь успешно удален.'},status=201)

    


#     # print("Received data:", data)

#     # username = data.get('username')
#     # fullname = data.get('fullname')
#     # email = data.get('email')
#     # password = data.get('password')
    

#     # if not username or not password or not email:
#     #     return JsonResponse({'message': 'Все поля обязательны!'}, status=400)

#     # try:
#     #     user = Person.objects.create_user(
#     #         username=username,
#     #         fullname=fullname,
#     #         email=email,
#     #         password=password)
#     #     print("User created successfully:", user)
#     #     return JsonResponse({'message': 'Пользователь успешно зарегистрирован.'}, status=201)
#     # except Exception as e:
#     #     print("Error creating user:", e)
#     #     return JsonResponse({'message': 'Ошибка при создании пользователя.'}, status=500)'''

# # Получение списка пользователей
# # #@method_decorator(csrf_exempt, name='dispatch')
# # @api_view(['GET'])
# # #@permission_classes([AllowAny])
# # def list_user(request):
# #     users = Person.objects.all()
# #     ser =PersonsSerializer(users, many = True)
    
# #     return Response(ser.data)

# class ListUser(ListAPIView):
#    queryset=Person.objects.all()
#    serializer_class =PersonsSerializer


# # аутентификация пользователя
# @api_view(['POST'])
# def login_user(request):
#    data=request.data
#    #data ={'username': 'Oleg', 'path':'/oleg/'}
#    if Person.objects.filter(username = data['username'], path =data['path']).exists():
#     return JsonResponse ({'message': 'its ok'},status=201)
#    else:
#     return JsonResponse ({'message': 'its no'},status=201)
   
# @api_view(['GET'])
# def hell(request):
#     return Response ("Hello")

   
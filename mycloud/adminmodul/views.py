from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework.generics import ListAPIView
from adminmodul.models import Person
from .serializers import PersonsSerializer
from django.http import JsonResponse
from rest_framework.viewsets import ViewSet,ModelViewSet
 
class PersonViewSet(ModelViewSet):
    queryset=Person.objects.all()
    serializer_class=PersonsSerializer
    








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

   
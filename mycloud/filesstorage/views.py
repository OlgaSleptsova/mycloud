from datetime import datetime
import json
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
from django.shortcuts import get_object_or_404
from django.http import FileResponse, Http404
from rest_framework.viewsets import ModelViewSet, ViewSet
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import generics
from rest_framework.views import APIView
from django.core.exceptions import ValidationError

from adminmodul.permissions import IsOwner

from .serializers import FileSerializer, FileUploadSerializer
from rest_framework.decorators import permission_classes
from rest_framework.permissions import IsAuthenticated, IsAdminUser

from .models import File
from django.shortcuts import render, redirect

from .forms import FileUploadForm
from rest_framework import status,permissions
from rest_framework.decorators import api_view
from venv import logger
from rest_framework.parsers import MultiPartParser, FormParser

import uuid

class FilesViewSet(ModelViewSet):
    queryset=File.objects.all()
    serializer_class= FileSerializer


#список файлов
@api_view(['GET'])
@permission_classes([IsAuthenticated,IsAdminUser])
def list_files(request):
    try:
        files = File.objects.all()
        serializer = FileSerializer(files, many=True)
        return Response(serializer.data, status=200)

    except Exception as e:
        logger.error(f"Error fetching files: {str(e)}", exc_info=True)
        return JsonResponse({'error': 'Произошла ошибка при получении файлов.'}, status=500)




# def hendle_uploaded_file(f):
#     with open(f"media/files/{f.name}","wb+") as destination:
#         for chunk in f.chunks():
#             destination.write(chunk)

# Загрузка файла
# MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB

# def validate_file_size(file):
#     if file.size > MAX_FILE_SIZE:
#         raise ValidationError("Размер файла не должен превышать 10 MB.")

# @api_view(['POST'])
# #@permission_classes([IsAuthenticated])
# def upload_file(request):
#     file = request.FILES['file']
    

#     try:
#         validate_file_size(file)
#     except ValidationError as e:
#         return JsonResponse({'error': str(e)}, status=400)

#     File.objects.create(name=file.name, file=file,size=file.size)
#     return JsonResponse({'message': 'Файл успешно загружен.'})

class FileUploadView(APIView):
    #parser_classes=[MultiPartParser,FormParser]
    serializer_class = FileUploadSerializer

    def post(self,request,*args,**kwargs):
        serializer=self.serializer_class(data=request.data, file=request.FILES['file'])
        #serializer=self.serializer_class(data=request.data,context={'file': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status = status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)




#удаление файла 
@api_view(['DELETE'])
@permission_classes([IsAuthenticated,IsAdminUser])  
def delete_file(request, file_id,user_id):
  
    try:
        file = File.objects.get(id=file_id, user_id =request.user.id)
        file.delete()
        return JsonResponse({'message': 'Файл удален.'})
    except File.DoesNotExist:
        return JsonResponse({'error': 'Файл не найден.'}, status=404)
    

# переименование файла
@api_view(['PUT'])
#@permission_classes([IsAuthenticated])
def rename_file(request, file_id):
    try:
        file = File.objects.get(id=file_id)
        new_name = request.data.get('name')

        if new_name:
            file.name = new_name
            file.save()
            return JsonResponse({'message': 'Имя файла успешно обновлено.'})
        else:
            return JsonResponse({'error': 'Новое имя не предоставлено.'}, status=400)

    except File.DoesNotExist:
        return JsonResponse({'error': 'Файл не найден.'}, status=404)
#измениение комментария к файлу
def update_comment(request, file_id):
    try:
        file = File.objects.get(id=file_id)

        # if file.user != request.user:
        #     return Response({'detail': 'У вас нет прав для редактирования комментария этого файла.'},
        #                      status=status.HTTP_403_FORBIDDEN)

        if 'comment' in request.data:
            new_comment = request.data['comment']

            if not new_comment:
                return Response({'detail': 'Комментарий не может быть пустым.'}, status=status.HTTP_400_BAD_REQUEST)

            if len(new_comment) > 500:
                return Response({'detail': 'Комментарий не может быть длиннее 500 символов.'},
                                status=status.HTTP_400_BAD_REQUEST)

            file.comment = new_comment
            file.save()

            serializer = FileSerializer(file)
            return Response(serializer.data, status=status.HTTP_200_OK)

        else:
            return Response({'detail': 'Комментарий не был передан.'}, status=status.HTTP_400_BAD_REQUEST)

    except File.DoesNotExist:
        return Response({'detail': 'Файл не найден.'}, status=status.HTTP_404_NOT_FOUND)    
#получение внешней ссылки
def generate_file_link(request, file_id):
    try:
        file = File.objects.get(id=file_id)

        print(f"File URL: {file.public_link}")

        file_url = file.public_link

        return JsonResponse({'link': file_url})

    except File.DoesNotExist:
        return JsonResponse({'error': 'Файл не найден.'}, status=404)


# скачивание файла

def download_file(request, file_id):
    doc = get_object_or_404(File, pk=file_id)
    
    # Проверка существования файла на диске
    if os.path.exists(doc.file.path):
        doc.last_downloaded = datetime.now()
        doc.save()
        return FileResponse(open(doc.file.path, 'rb'), as_attachment=True)
    else:
        raise Http404("Файл не найден")
    

# скачивание файла по внешней ссылке

def download_file2(request,op1):
    doc2 = File.objects.get(public_link=op1)
    if os.path.exists(doc2.file.path):
        doc2.last_downloaded = datetime.now()
        doc2.save()
        return FileResponse(open(doc2.file.path, 'rb'), as_attachment=True)
    else:
        raise Http404("Файл не найден")


   

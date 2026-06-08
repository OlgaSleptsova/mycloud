from datetime import datetime

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
from django.shortcuts import get_object_or_404
from django.http import FileResponse, Http404
from rest_framework.viewsets import ModelViewSet

from .serializers import PersonsSerializer

from .models import File
from django.shortcuts import render, redirect

from .forms import FileUploadForm


class FilesViewSet(ModelViewSet):
    queryset=File.objects.all()
    serializer_class=PersonsSerializer

# def hendle_uploaded_file(f):
#     with open(f"media/files/{f.name}","wb+") as destination:
#         for chunk in f.chunks():
#             destination.write(chunk)

# Загрузка файла
def upload_file(request):
    if request.method == 'POST':
     form = FileUploadForm(request.POST, request.FILES)
     file = request.FILES['file']
     if form.is_valid():
        # hendle_uploaded_file(form.cleaned_data['file'])
        fp = File(file = form.cleaned_data['file'],name = file.name,size=file.size,user =form.cleaned_data['user'])
        fp.save()
        return JsonResponse({'message': 'Файл успешно загружен.'})
    else:
     form = FileUploadForm()
     
     return render(request, 'upload.html',{'form': form})
    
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
    doc = op1 
    doc2 = File.objects.get(public_link=op1)
   
    if os.path.exists(doc2.file.path):
        doc2.last_downloaded = datetime.now()
        doc2.save()
        return FileResponse(open(doc2.file.path, 'rb'), as_attachment=True)
    else:
        raise Http404("Файл не найден")
   
   # return HttpResponse(f'Hello{doc2.last_downloaded}')
    # # Проверка существования файла на диске
    # if os.path.exists(doc.public_link):
    #     return FileResponse(open(doc.public_link, 'rb'), as_attachment=True)
    # else:
    #     print(doc)
    #     raise Http404("Файл не найден")
from django.urls import include, path
from django.contrib.auth.views import LogoutView
from rest_framework.routers import DefaultRouter

#from adminmodul.views import ListUser, PersonViewSet,my_view,register_user,delete_user,login_user
from .views import  FilesViewSet, upload_file, generate_file_link,download_file, download_file2
from django.conf import settings
from django.conf.urls.static import static
r=DefaultRouter()
r.register('files', FilesViewSet)

urlpatterns = [
 path('upload/', upload_file), 
 path('file_link/<int:file_id>/', generate_file_link),
 path('download_file/<int:file_id>/', download_file),
 path('download_file2/<path:op1>', download_file2),

] +r.urls 
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
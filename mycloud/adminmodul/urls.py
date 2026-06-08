

from django.urls import include, path
from django.contrib.auth.views import LogoutView
from rest_framework.routers import DefaultRouter

#from adminmodul.views import ListUser, PersonViewSet,my_view,register_user,delete_user,login_user
from adminmodul.views import  PersonViewSet
r=DefaultRouter()
r.register('persons', PersonViewSet)

urlpatterns = [
  
     path('logout/', LogoutView.as_view(), name='logout'),
] +r.urls
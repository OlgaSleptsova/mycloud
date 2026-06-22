from django.contrib import admin

from .models import PathPerson

#zfrom django.contrib.auth.models import User


class PathPersonAdmin(admin.ModelAdmin):
 list_display = ('id','userpath','path')
    




admin.site.register(PathPerson, PathPersonAdmin)


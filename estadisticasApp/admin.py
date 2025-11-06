from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Nacimiento, AtencionMadre

admin.site.register(Nacimiento)
admin.site.register(AtencionMadre)

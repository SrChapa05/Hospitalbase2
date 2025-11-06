from django.contrib import admin
from .models import FichaMedica

# Register your models here.


admin.site.register(FichaMedica)

class FichaMedicaAdmin(admin.ModelAdmin):
    list_display = ('paciente', 'medico', 'fecha_creacion')
    search_fields = ('paciente__username', 'medico__username')
    
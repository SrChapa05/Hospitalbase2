from django.db import models
from django.contrib.auth.models import User
from UsuarioApp.models import Profile, Position


class Hijo(models.Model):
    madre = models.ForeignKey(User, on_delete=models.CASCADE, related_name='hijos')
    nombre = models.CharField(max_length=100)
    fecha_nacimiento = models.DateField()
    observaciones = models.TextField(blank=True)

    def __str__(self):
        return f"{self.nombre} (hijo de {self.madre.username})"

class FichaMedica(models.Model):
    madre = models.ForeignKey(User, on_delete=models.CASCADE, related_name='fichas_madre')

    hijo = models.ForeignKey(Hijo, on_delete=models.CASCADE, null=True, blank=True)
    diagnostico = models.TextField(default="Sin diagnostico")
    tratamiento = models.TextField(default="Sin tratamiento")
    observaciones = models.TextField(blank=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    fecha = models.DateField()
    etapa = models.CharField(max_length=20, choices=[
        ('antes', 'Antes del parto'),
        ('durante', 'Durante el parto'),
        ('despues', 'Después del parto')
    ])
    antecedentes = models.TextField(blank=True)
    complicaciones = models.TextField(blank=True)

    def __str__(self):
        if self.hijo:
            return f"Ficha de {self.hijo.nombre} ({self.etapa})"
        return f"Ficha de {self.madre.username} ({self.etapa})"

class Log(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    accion = models.CharField(max_length=255)
    modelo_afectado = models.CharField(max_length=100)
    objeto_id = models.CharField(max_length=50, null=True, blank=True)
    fecha = models.DateTimeField(auto_now_add=True)
    detalles = models.TextField(blank=True)

    class Meta:
        ordering = ['-fecha']

    def __str__(self):
        return f"{self.fecha} - {self.usuario} - {self.accion}"
    

    
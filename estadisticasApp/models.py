from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User

class Nacimiento(models.Model):
    fecha = models.DateField()
    madre = models.ForeignKey(User, on_delete=models.CASCADE)
    hijo_nombre = models.CharField(max_length=100)

class AtencionMadre(models.Model):
    fecha = models.DateField()
    madre = models.ForeignKey(User, on_delete=models.CASCADE)
    tipo = models.CharField(max_length=100)

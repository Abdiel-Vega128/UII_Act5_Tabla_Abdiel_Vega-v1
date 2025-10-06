from django.db import models

# Create your models here.
class Antiguedad(models.Model):
    nombre = models.CharField(max_length=100)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_modificacion = models.DateTimeField(auto_now=True)
    # es para el administrador servidor admin
    def __str__(self):
        return self.nombre 
from django.contrib import admin

# Register your models here.
from .models import Antiguedad
# registrar el modelo Antiguedad en el admin
admin.site.register(Antiguedad)
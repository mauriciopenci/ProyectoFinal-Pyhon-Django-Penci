from django.db import models
from django.contrib.auth.models import User

# Modelo para extender la información del usuario
class Perfil(models.Model):
    # Relación con el usuario base de Django
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    
    # Campos adicionales requeridos por la consigna
    biografia = models.TextField(null=True, blank=True)
    avatar = models.ImageField(upload_to='avatares', null=True, blank=True)

    def __str__(self):
        return f"Perfil de {self.user.username}"
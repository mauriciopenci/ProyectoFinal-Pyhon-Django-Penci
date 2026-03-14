from django.db import models
from django.contrib.auth.models import User

class Mensaje(models.Model):
    emisor = models.ForeignKey(User, on_delete=models.CASCADE, related_name="mensajes_enviados")
    receptor = models.ForeignKey(User, on_delete=models.CASCADE, related_name="mensajes_recibidos")
    contenido = models.TextField()
    fecha_envio = models.DateTimeField(auto_now_add=True)
    leido = models.BooleanField(default=False)
    # Control de visibilidad para el receptor
    borrado_receptor = models.BooleanField(default=False)

    def __str__(self):
        return f"De {self.emisor} para {self.receptor} - {self.fecha_envio.strftime('%d/%m/%Y %H:%M')}"
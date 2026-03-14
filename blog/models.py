from django.db import models
from django.contrib.auth.models import User
from ckeditor.fields import RichTextField

class Post(models.Model):
    """
    Modelo para las publicaciones del blog. 
    Incluye relación con el usuario y soporte para contenido enriquecido.
    """
    titulo = models.CharField(max_length=200)
    subtitulo = models.CharField(max_length=200)
    
    # Uso de RichTextField para permitir formato profesional en el contenido
    contenido = RichTextField()
    
    fecha = models.DateTimeField(auto_now_add=True)
    
    # Imagen opcional para el encabezado del post
    imagen = models.ImageField(upload_to='blog_images/', null=True, blank=True)
    
    # Relación ForeignKey para vincular el post con un autor único
    # on_delete=models.CASCADE asegura que si se borra el usuario, se borren sus posts
    autor = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.titulo} | {self.autor}"
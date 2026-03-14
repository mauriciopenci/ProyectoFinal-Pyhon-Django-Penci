from django.contrib import admin
from .models import Post

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    # Usamos los nombres que pusimos en el models.py
    list_display = ('titulo', 'autor', 'fecha')
    search_fields = ('titulo', 'subtitulo')
from django.contrib.admin import site, register, ModelAdmin
from .models import Perfil

@register(Perfil)
class PerfilAdmin(ModelAdmin):
    list_display = ('user',)
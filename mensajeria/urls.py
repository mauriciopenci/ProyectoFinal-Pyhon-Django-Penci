from django.urls import path
from .views import bandeja_entrada, eliminar_mensaje

urlpatterns = [
    path('', bandeja_entrada, name='bandeja'),
    # Ruta para procesar el borrado lógico del mensaje
    path('eliminar/<int:pk>/', eliminar_mensaje, name='eliminar_mensaje'),
]
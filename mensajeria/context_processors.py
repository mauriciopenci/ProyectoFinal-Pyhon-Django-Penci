from .models import Mensaje

def contador_mensajes(request):
    if request.user.is_authenticated:
        # Contamos cuántos mensajes tiene el usuario que NO han sido leídos
        cantidad = Mensaje.objects.filter(receptor=request.user, leido=False).count()
        return {'notificaciones_mensajes': cantidad}
    return {'notificaciones_mensajes': 0}
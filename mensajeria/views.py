from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import Mensaje

@login_required
def bandeja_entrada(request):
    # Filtro para mostrar solo mensajes que el receptor NO marcó como borrados
    mensajes = Mensaje.objects.filter(receptor=request.user, borrado_receptor=False).order_by('-fecha_envio')
    
    # Marcar todos como leídos al entrar a la bandeja
    mensajes.update(leido=True)
    
    # Lógica para enviar un mensaje nuevo
    usuarios = User.objects.exclude(username=request.user.username)
    
    if request.method == "POST":
        receptor_id = request.POST.get("receptor")
        contenido = request.POST.get("contenido")
        if receptor_id and contenido:
            receptor = User.objects.get(id=receptor_id)
            Mensaje.objects.create(emisor=request.user, receptor=receptor, contenido=contenido)
            return redirect('bandeja')

    return render(request, 'mensajeria/bandeja.html', {'mensajes': mensajes, 'usuarios': usuarios})

@login_required
def eliminar_mensaje(request, pk):
    # Acción de borrado lógico para el receptor
    mensaje = get_object_or_404(Mensaje, id=pk, receptor=request.user)
    mensaje.borrado_receptor = True
    mensaje.save()
    return redirect('bandeja')
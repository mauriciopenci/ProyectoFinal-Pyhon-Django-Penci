from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from .forms import RegistroForm, UserEditForm, PerfilForm
from .models import Perfil

# Vista para el Login
def login_request(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            usuario = form.cleaned_data.get('username')
            clave = form.cleaned_data.get('password')
            user = authenticate(username=usuario, password=clave)
            if user is not None:
                login(request, user)
                return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, "accounts/login.html", {"form": form})

# Vista para el Registro
def register(request):
    if request.method == "POST":
        form = RegistroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = RegistroForm()
    return render(request, "accounts/register.html", {"form": form})

# Vista para cerrar sesión
def logout_request(request):
    logout(request)
    return redirect("home")

# Vista para ver el Perfil
@login_required
def profile_view(request):
    perfil, created = Perfil.objects.get_or_create(user=request.user)
    return render(request, 'accounts/profile.html', {'perfil': perfil})

# Vista para editar el Perfil (la que tenías en la imagen)
@login_required
def edit_profile(request):
    usuario = request.user
    perfil, created = Perfil.objects.get_or_create(user=usuario)

    if request.method == 'POST':
        form_user = UserEditForm(request.POST, instance=usuario)
        form_perfil = PerfilForm(request.POST, request.FILES, instance=perfil)

        if form_user.is_valid() and form_perfil.is_valid():
            form_user.save()
            form_perfil.save()
            return redirect('profile')
    else:
        form_user = UserEditForm(instance=usuario)
        form_perfil = PerfilForm(instance=perfil)

    return render(request, 'accounts/edit_profile.html', {
        'form_user': form_user,
        'form_perfil': form_perfil
    })
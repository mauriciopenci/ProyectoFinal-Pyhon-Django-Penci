from django.urls import path
from django.contrib.auth import views as auth_views
# Importamos todas las funciones que creamos en views.py
from .views import login_request, register, logout_request, profile_view, edit_profile

urlpatterns = [
    path('login/', login_request, name="login"),
    path('signup/', register, name="register"),
    path('logout/', logout_request, name="logout"),
    path('profile/', profile_view, name="profile"),
    path('profile/edit/', edit_profile, name="edit_profile"),
    path('password/', auth_views.PasswordChangeView.as_view(template_name='accounts/password_change.html', success_url='/accounts/profile/'), name='password_change'),
]
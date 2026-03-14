from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from blog.views import PostList 

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Inicio del sitio
    path('', PostList.as_view(), name='home'), 
    
    # Rutas de las apps
    path('pages/', include('blog.urls')),
    path('accounts/', include('accounts.urls')),
    path('mensajes/', include('mensajeria.urls')),
]

# Para las imagenes
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
# Proyecto Final - Blog de Mauricio Penci

Este proyecto es una plataforma de gestión de contenidos desarrollada con el framework Django. Implementa un sistema completo de usuarios, blog con texto enriquecido y mensajería interna.

### 🎥 Video de demostración del funcionamiento:
[Ver video en Google Drive] 
https://drive.google.com/file/d/16twc3lcttpwOCJxACzcevPIg0hznxNDI/view?usp=sharing

## Requisitos Técnicos Implementados

* **CRUD de Posteos**: Implementación mediante Class Based Views (CBV).
* **Seguridad**: Uso de `LoginRequiredMixin` y `UserPassesTestMixin` para control de acceso y autoría.
* **Texto Enriquecido**: Integración de `django-ckeditor` para la edición de contenidos.
* **Gestión de Usuarios**: Registro, login y edición de perfiles con carga de avatares.
* **Mensajería**: Sistema asincrónico de comunicación entre usuarios.

## Instrucciones de Instalación

1. Clonar repositorio.
2. Crear entorno virtual: `python -m venv venv`.
3. Activar entorno virtual: `.\venv\Scripts\activate` (Windows).
4. Instalar dependencias: `pip install -r requirements.txt`.
5. Ejecutar migraciones:
   ```bash
   python manage.py makemigrations
   python manage.py migrate

# Proyecto Final - Blog Mauricio Elias Penci


from django.contrib import admin
from django.urls import path, include  # <-- No olvides importar 'include'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('nocode_app.urls')),  # <-- Incluye el archivo de rutas que acabamos de crear
]
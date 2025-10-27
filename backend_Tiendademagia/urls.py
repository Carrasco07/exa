from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    # Incluir las URLs de la app_Tiendademagia
    path('', include('app_Tiendademagia.urls')), 
]

# NECESARIO: Configuración para servir archivos MEDIA (imágenes) en desarrollo
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from procedimientos import views
from procedimientos.views import obtener_precio_producto 



urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.inicio, name='home'),
    path('inicio/', views.inicio, name='inicio'),
    path('catalogo/', views.catalogo, name='catalogo'),
    path('comentarios/', views.lista_comentarios, name='lista_comentarios'),
    path('comentarios/nuevo/', views.nuevo_comentario, name='nuevo_comentario'),
    path('api/precio-producto/<int:producto_id>/', obtener_precio_producto, name='obtener_precio_producto'),

]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('catalogo/', views.catalogo, name='catalogo'),
    path('comentarios/', views.lista_comentarios, name='lista_comentarios'),
    path('comentarios/nuevo/', views.nuevo_comentario, name='nuevo_comentario'),
]
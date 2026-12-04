from django.shortcuts import render, redirect
from django.contrib import messages
from inventario.models import Producto
from .models import Comentario
from .forms import ComentarioForm

def inicio(request):
    return render(request, 'inicio.html')

def catalogo(request):
    productos = Producto.objects.filter(activo=True)
    return render(request, 'catalogo.html', {'productos': productos})

def lista_comentarios(request):
    comentarios = Comentario.objects.all().order_by('-fecha')
    return render(request, 'comentarios.html', {'comentarios': comentarios})

def nuevo_comentario(request):
    if request.method == 'POST':
        form = ComentarioForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, '¡Gracias! Tu comentario ha sido publicado correctamente.')
            return redirect('lista_comentarios')
    else:
        form = ComentarioForm()
    return render(request, 'comentario_form.html', {'form': form})

from django.http import JsonResponse
# Si Producto está en procedimientos/models.py, usa:
from .models import Producto
# (NOTA: Si Producto está en la carpeta productos, cambia la línea de arriba por: from productos.models import Producto)

def obtener_precio_producto(request, producto_id):
    try:
        producto = Producto.objects.get(id=producto_id)
        # Asegúrate de que '.precio' coincida con el campo de precio en tu modelo Producto
        return JsonResponse({'precio': float(producto.precio_venta)})
    except Producto.DoesNotExist:
        return JsonResponse({'error': 'Producto no encontrado'}, status=404)

from django.shortcuts import render

from django.http import JsonResponse
from inventario.models import Producto  # Ajusta la ruta si Producto está en otra app

def obtener_precio_producto(request, producto_id):
    try:
        producto = Producto.objects.get(id=producto_id)
        # IMPORTANTE: Cambia 'precio_venta' por el nombre exacto del campo en tu modelo Producto
        return JsonResponse({'precio': float(producto.precio_venta)})
    except Producto.DoesNotExist:
        return JsonResponse({'precio': 0})


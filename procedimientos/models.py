from django.db import models
from personas.models import Cliente, Vendedor
from inventario.models import Producto

class Venta(models.Model):
    fecha_hora = models.DateTimeField(auto_now_add=True, verbose_name="Fecha y hora")
    vendedor = models.ForeignKey(Vendedor, on_delete=models.PROTECT)
    cliente = models.ForeignKey(Cliente, on_delete=models.PROTECT)

    def __str__(self):
        return f"Venta #{self.id} - {self.cliente}"

    @property
    def total(self):
        return sum(detalle.subtotal for detalle in self.detalles.all())

class DetalleVenta(models.Model):
    venta = models.ForeignKey(Venta, related_name='detalles', on_delete=models.PROTECT)
    producto = models.ForeignKey(Producto, on_delete=models.PROTECT)
    cantidad = models.PositiveIntegerField(default=1)
    precio_actual = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Precio actual (Q)")

    @property
    def subtotal(self):
        return self.cantidad * self.precio_actual

    def save(self, *args, **kwargs):
        if not self.precio_actual and self.producto:
            self.precio_actual = self.producto.precio_venta
        super().save(*args, **kwargs)

class Comentario(models.Model):
    fecha = models.DateTimeField(auto_now_add=True)
    nombre = models.CharField(max_length=100, blank=True, null=True, verbose_name="Nombre (Opcional)")
    contenido = models.TextField()

    def __str__(self):
        autor = self.nombre if self.nombre else "Anónimo"
        return f"{autor} - {self.fecha.strftime('%d/%m/%Y')}"

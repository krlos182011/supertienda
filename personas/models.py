from django.db import models
from django.core.validators import RegexValidator

dpi_validator = RegexValidator(
    regex=r'^\d{13}$',
    message='El DPI debe contener exactamente 13 dígitos numéricos.'
)

class PersonaBase(models.Model):
    dpi = models.CharField(max_length=13, unique=True, validators=[dpi_validator], verbose_name="DPI")
    nombres = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=100)
    telefonos = models.CharField(max_length=50, verbose_name="Teléfonos")
    email = models.EmailField(blank=True, null=True)
    direccion = models.TextField(verbose_name="Dirección")
    activo = models.BooleanField(default=True)

    class Meta:
        abstract = True

    def __str__(self):
        return f"{self.nombres} {self.apellidos} ({self.dpi})"

class Cliente(PersonaBase):
    class Meta:
        verbose_name = "Cliente"
        verbose_name_plural = "Clientes"

class Vendedor(PersonaBase):
    class Meta:
        verbose_name = "Vendedor"
        verbose_name_plural = "Vendedores"

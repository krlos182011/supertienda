from django.contrib import admin
from django.http import HttpResponse
from django.template.loader import render_to_string
from django.utils.html import format_html
from django.urls import path
from xhtml2pdf import pisa
from .models import Venta, DetalleVenta, Comentario


class DetalleVentaInline(admin.TabularInline):
    model = DetalleVenta
    extra = 1
    readonly_fields = ('ver_subtotal',)

    def ver_subtotal(self, obj):
        return f"Q {obj.subtotal:,.2f}" if obj.id else "Q 0.00"
    ver_subtotal.short_description = "Subtotal"


@admin.register(Venta)
class VentaAdmin(admin.ModelAdmin):
    list_display = ('id', 'fecha_hora', 'cliente', 'vendedor', 'ver_total', 'boton_factura')
    inlines = [DetalleVentaInline]
    actions = ['generar_pdf_seleccionadas']

    class Media:
        js = ('js/venta_admin.js',)

    def ver_total(self, obj):
        return f"Q {obj.total:,.2f}"
    ver_total.short_description = "Total Venta"

    def boton_factura(self, obj):
        return format_html(
            '<a class="button" href="pdf/{}/" target="_blank">Generar Factura PDF</a>',
            obj.id
        )
    boton_factura.short_description = "Factura"

    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path('pdf/<int:venta_id>/', self.admin_site.admin_view(self.generar_factura_individual), name='venta-pdf'),
        ]
        return custom_urls + urls

    def generar_factura_individual(self, request, venta_id):
        venta = Venta.objects.get(pk=venta_id)
        html = render_to_string('pdf/factura.html', {'ventas': [venta], 'es_factura': True})
        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = f'inline; filename="factura_{venta.id}.pdf"'
        pisa.CreatePDF(html, dest=response)
        return response

    @admin.action(description="Generar informe PDF de ventas seleccionadas")
    def generar_pdf_seleccionadas(self, request, queryset):
        html = render_to_string('pdf/factura.html', {'ventas': queryset, 'es_factura': False})
        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = 'attachment; filename="reporte_ventas.pdf"'
        pisa.CreatePDF(html, dest=response)
        return response


@admin.register(DetalleVenta)
class DetalleVentaAdmin(admin.ModelAdmin):
    list_display = ('venta', 'producto', 'cantidad', 'precio_actual', 'ver_subtotal')

    def ver_subtotal(self, obj):
        return f"Q {obj.subtotal:,.2f}"
    ver_subtotal.short_description = "Subtotal"


@admin.register(Comentario)
class ComentarioAdmin(admin.ModelAdmin):
    list_display = ('fecha', 'nombre', 'contenido')

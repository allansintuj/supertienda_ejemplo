from django.contrib import admin
from .models import Venta, DetalleVenta
from django.urls import reverse
from django.utils.html import format_html

class DetalleVentaInline(admin.TabularInline):
    model = DetalleVenta
    extra = 1
    readonly_fields = ('precio_unitario', 'subtotal')

@admin.register(Venta)
class VentaAdmin(admin.ModelAdmin):
    list_display = ('id', 'fecha_hora', 'vendedor', 'cliente', 'mostrar_total', 'boton_pdf')
    list_filter = ('fecha_hora', 'vendedor')
    search_fields = ('cliente__nombres', 'cliente__apellidos', 'cliente__dpi', 'vendedor__nombres', 'vendedor__apellidos')
    inlines = [DetalleVentaInline]
    readonly_fields = ('mostrar_total_form', 'boton_pdf')
    raw_id_fields = ('vendedor', 'cliente')

    @admin.display(description="Total General")
    def mostrar_total(self, obj):
        """Muestra el total formateado en la lista general de ventas"""
        return f"Q {obj.total:.2f}"

    @admin.display(description="Total General de la Venta")
    def mostrar_total_form(self, obj):
        """Muestra el total formateado dentro del formulario de detalle de la venta"""
        if obj.pk is None:
            return "Q 0.00 (Guarde la venta primero para calcular los detalles)"
        return f"Q {obj.total:.2f}"

    @admin.display(description="Acciones PDF")
    def boton_pdf(self, obj):
        """Genera un botón estilizado con los colores del Admin de Django"""
        if obj.pk:
            url = reverse('generar_pdf_xhtml2pdf', args=[obj.id])
            return format_html(
                '<a class="button" href="{}" target="_blank" style="background-color: #417690; color: white; padding: 6px 12px; border-radius: 4px; text-decoration: none; font-weight: bold;">Factura</a>',
                url
            )
        return ""

@admin.register(DetalleVenta)
class DetalleVentaAdmin(admin.ModelAdmin):
    list_display = ('venta', 'producto', 'cantidad', 'precio_unitario', 'subtotal')
    list_filter = ('producto',)
    search_fields = ('producto__nombre', 'venta__id')
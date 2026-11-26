from django.db import models
from django.utils import timezone
from personas.models import Vendedor, Cliente
from inventario.models import Producto

class Venta(models.Model):
    fecha_hora = models.DateTimeField(default=timezone.now, verbose_name="Fecha y Hora")
    vendedor = models.ForeignKey(Vendedor, on_delete=models.PROTECT, verbose_name="Vendedor")
    cliente = models.ForeignKey(Cliente, on_delete=models.PROTECT, verbose_name="Cliente")

    @property
    def total(self):
        """Suma los subtotales de todos los detalles asociados a esta venta"""
        return sum(detalle.subtotal for detalle in self.detalles.all())

    def __str__(self):
        return f"Venta #{self.id} - {self.fecha_hora.strftime('%Y-%m-%d %H:%M')}"


class DetalleVenta(models.Model):
    venta = models.ForeignKey(Venta, related_name='detalles', on_delete=models.PROTECT, verbose_name="Venta")
    producto = models.ForeignKey(Producto, on_delete=models.PROTECT, verbose_name="Producto")
    cantidad = models.PositiveIntegerField(default=1, verbose_name="Cantidad")
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Precio Unitario", blank=True, null=True)

    def save(self, *args, **kwargs):
        if not self.precio_unitario:
            self.precio_unitario = self.producto.precio_venta
        super().save(*args, **kwargs)

    @property
    def subtotal(self):
        """Calcula el subtotal multiplicando cantidad por precio unitario"""
        if self.cantidad and self.precio_unitario:
            return self.cantidad * self.precio_unitario
        return 0.00

    def __str__(self):
        return f"{self.cantidad}x {self.producto.nombre} (Venta #{self.venta.id})"
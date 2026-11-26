from django.db import models

class Cliente(models.Model):
    dpi = models.CharField(max_length=13, unique=True, verbose_name="DPI")
    nombres = models.CharField(max_length=100, verbose_name="Nombres")
    apellidos = models.CharField(max_length=100, verbose_name="Apellidos")
    telefonos = models.CharField(max_length=20, verbose_name="Teléfonos")
    email = models.EmailField(unique=True, verbose_name="Email")
    direccion = models.TextField(verbose_name="Dirección")

    def __str__(self):
        return f"{self.nombres} {self.apellidos} (DPI: {self.dpi})"


class Vendedor(models.Model):
    dpi = models.CharField(max_length=13, unique=True, verbose_name="DPI")
    nombres = models.CharField(max_length=100, verbose_name="Nombres")
    apellidos = models.CharField(max_length=100, verbose_name="Apellidos")
    telefonos = models.CharField(max_length=20, verbose_name="Teléfonos")
    email = models.EmailField(unique=True, verbose_name="Email")
    direccion = models.TextField(verbose_name="Dirección")

    class Meta:
        # Nombre legible en singular
        verbose_name = "Vendedor"
        
        # Nombre legible en plural personalizado
        verbose_name_plural = "Vendedores"

    def __str__(self):
        return f"{self.nombres} {self.apellidos} (DPI: {self.dpi})"
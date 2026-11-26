from django.contrib import admin
from django.urls import path
from .views import generar_pdf_xhtml2pdf

# Personalización del sitio de Administración
admin.site.site_header = "Sitio administrativo de Supertienda, S.A."    # Encabezado superior azul
admin.site.site_title = "Supertienda, S.A."                  # Título de la pestaña del navegador
admin.site.index_title = "Sitio administrativo de Supertienda, S.A." # Subtítulo en la página de inicio

urlpatterns = [
    path('ventas/<int:venta_id>/pdf-html/', generar_pdf_xhtml2pdf, name='generar_pdf_xhtml2pdf'),
]
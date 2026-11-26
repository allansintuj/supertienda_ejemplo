from django.shortcuts import render

from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from django.template.loader import render_to_string
from xhtml2pdf import pisa
from .models import Venta

def generar_pdf_xhtml2pdf(request, venta_id):
    # 1. Obtener la venta
    venta = get_object_or_404(Venta, id=venta_id)
    
    # 2. Contexto con los datos para la plantilla
    context = {'venta': venta}
    
    # 3. Renderizar la plantilla HTML a una cadena de texto
    html_string = render_to_string('ventas/factura_pdf.html', context)
    
    # 4. Configurar la respuesta HTTP para PDF
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'inline; filename="factura_{venta.id}.pdf"'
    
    # 5. Generar el PDF usando xhtml2pdf
    pisa_status = pisa.CreatePDF(
        html_string, 
        dest=response
    )
    
    # 6. Validar si hubo errores en la conversión
    if pisa_status.err:
        return HttpResponse(f'Error al generar el PDF <pre>{html_string}</pre>', status=500)
        
    return response
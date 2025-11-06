from django.shortcuts import render

# Create your views here.
from django.utils.timezone import now
from datetime import timedelta
from .models import Nacimiento, AtencionMadre
from django.shortcuts import render
from django.http import HttpResponse
from django.utils.timezone import now
from datetime import timedelta
from openpyxl import Workbook

# Importa tus modelos desde la app donde están definidos



def estadisticas_hospital(request):
    hoy = now().date()
    semana = hoy - timedelta(days=7)
    mes = hoy - timedelta(days=30)
    año = hoy - timedelta(days=365)

    estadisticas = {
        "hijos_nacidos_ano": Nacimiento.objects.filter(fecha__gte=año).count(),
        "hijos_nacidos_mes": Nacimiento.objects.filter(fecha__gte=mes).count(),
        "hijos_nacidos_semana": Nacimiento.objects.filter(fecha__gte=semana).count(),

        "madres_atendidas_ano": AtencionMadre.objects.filter(fecha__gte=año).values("madre").distinct().count(),
        "madres_atendidas_mes": AtencionMadre.objects.filter(fecha__gte=mes).values("madre").distinct().count(),
        "madres_atendidas_semana": AtencionMadre.objects.filter(fecha__gte=semana).values("madre").distinct().count(),
    }

    return render(request, "pages/estadisticas/hospital.html", {"estadisticas": estadisticas})

def exportar_estadisticas_excel(request):
    hoy = now().date()
    semana = hoy - timedelta(days=7)
    mes = hoy - timedelta(days=30)
    año = hoy - timedelta(days=365)

    wb = Workbook()
    ws = wb.active
    ws.title = "Estadísticas Hospitalarias"

    ws.append(["Indicador", "Cantidad"])
    ws.append(["Hijos nacidos en el último año", Nacimiento.objects.filter(fecha__gte=año).count()])
    ws.append(["Hijos nacidos en el último mes", Nacimiento.objects.filter(fecha__gte=mes).count()])
    ws.append(["Hijos nacidos en la última semana", Nacimiento.objects.filter(fecha__gte=semana).count()])
    ws.append(["Madres atendidas en el último año", AtencionMadre.objects.filter(fecha__gte=año).values("madre").distinct().count()])
    ws.append(["Madres atendidas en el último mes", AtencionMadre.objects.filter(fecha__gte=mes).values("madre").distinct().count()])
    ws.append(["Madres atendidas en la última semana", AtencionMadre.objects.filter(fecha__gte=semana).values("madre").distinct().count()])

    response = HttpResponse(
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
    response["Content-Disposition"] = 'attachment; filename="estadisticas_hospital.xlsx'
    wb.save(response)
    return response

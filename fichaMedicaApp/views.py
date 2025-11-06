from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import FichaMedica, Hijo, Log
from .forms import FichaMedicaForm, HijoForm
from utils.logging import registrar_log
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.http import HttpResponseForbidden
from fichaMedicaApp.models import Log
from utils.logging import registrar_log


@login_required
def ficha_madre_detalle(request, madre_id):
    madre = get_object_or_404(User, id=madre_id)
    role = request.user.profile.position_FK.permission_code

    # Permitir acceso si:
    # - Es superusuario
    # - Es médico
    # - Es paciente y está viendo su propia ficha
    if not (
        request.user.is_superuser
        or request.user.groups.filter(name='Medico').exists()
        or (role == 'PACIENTE' and request.user.id == madre.id)
    ):
        return render(request, '403.html')  # acceso denegado real

    fichas_madre = FichaMedica.objects.filter(madre=madre, hijo__isnull=True)
    hijos = Hijo.objects.filter(madre=madre)
    fichas_hijos = FichaMedica.objects.filter(hijo__in=hijos)

    registrar_log(
        usuario=request.user,
        accion="Acceso a ficha madre detallada",
        modelo="User",
        objeto_id=madre_id,
        detalles=f"El usuario accedió a la ficha de {madre.get_full_name()}"
    )

    context = {
        'madre': madre,
        'fichas_madre': fichas_madre,
        'hijos': hijos,
        'fichas_hijos': fichas_hijos,
    }
    return render(request, 'pages/plantilla/ficha_madre_detallada.html', context)


def crear_ficha_medica(request, madre_id=None):
    try:
        paciente = User.objects.get(id=madre_id)
    except User.DoesNotExist:
        registrar_log(
            usuario=request.user,
            accion="Intento fallido de creación de ficha",
            modelo="FichaMedica",
            objeto_id=madre_id,
            detalles=f"Paciente con ID {madre_id} no existe"
        )
        messages.error(request, f"No se encontró el paciente con ID {madre_id}.")
        return redirect("ver_pacientes")

    madre_id = madre_id or request.POST.get('madre') or request.GET.get('madre')
    form = FichaMedicaForm(request.POST or None, madre_id=madre_id)

    if request.method == 'POST':
        if form.is_valid():
            ficha = form.save(commit=False)
            ficha.paciente = paciente
            ficha.medico = request.user
            ficha.save()

            registrar_log(
                usuario=request.user,
                accion="Creación de ficha médica",
                modelo="FichaMedica",
                objeto_id=ficha.id,
                detalles=f"Ficha creada para {paciente.get_full_name()}"
            )

            messages.success(request, "Ficha médica creada con éxito.")
            return redirect('ver_pacientes')
        else:
            registrar_log(
                usuario=request.user,
                accion="Formulario inválido al crear ficha",
                modelo="FichaMedica",
                objeto_id=None,
                detalles="El formulario no pasó la validación"
            )

    return render(request, 'pages/plantilla/crear_ficha_medica.html', {'form': form})


def ver_pacientes(request):
    role = request.user.profile.position_FK.permission_code

    if role == 'MEDICO':
        pacientes = User.objects.filter(fichas_madre__medico=request.user).distinct()
    elif role in ['ADMIN', 'GERENCIA']:
        pacientes = User.objects.filter(
            profile__position_FK__permission_code='PACIENTE'
        ).exclude(id__isnull=True)
    else:
        pacientes = User.objects.none()

    registrar_log(
        usuario=request.user,
        accion="Acceso a vista de pacientes",
        modelo="User",
        detalles=f"Rol: {role}, pacientes visibles: {pacientes.count()}"
    )

    return render(request, 'pages/plantilla/ver_pacientes.html', {
        'pacientes': pacientes,
        'es_admin': role in ['ADMIN', 'GERENCIA']
    })
    
import openpyxl
from django.http import HttpResponse
# ajusta según tu estructura

from openpyxl import Workbook
from django.http import HttpResponse
from fichaMedicaApp.models import Log  # ajusta si el modelo está en otra app

def exportar_trazabilidad_excel(request):
    wb = Workbook()
    ws = wb.active
    ws.title = "Trazabilidad"

    # Encabezados
    ws.append(["Usuario", "Acción", "Modelo", "ID Objeto", "Fecha", "Detalles"])

    # Todos los registros
    logs = Log.objects.all().order_by("-fecha")  # ← sin filtros

    for log in logs:
        ws.append([
            str(log.usuario),
            log.accion,
            log.modelo_afectado,
            log.objeto_id,
            log.fecha.strftime("%Y-%m-%d %H:%M:%S"),
            log.detalles
        ])

    response = HttpResponse(
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
    response["Content-Disposition"] = 'attachment; filename="trazabilidad.xlsx'
    wb.save(response)
    return response


@login_required
def crear_hijo(request):
    form = HijoForm(request.POST or None)
    if request.method == 'POST':
        if form.is_valid():
            hijo = form.save()
            registrar_log(
                usuario=request.user,
                accion="Creación de hijo",
                modelo="Hijo",
                objeto_id=hijo.id,
                detalles=f"Hijo creado para madre ID {hijo.madre.id}"
            )
            return redirect('ficha_madre_detalle', madre_id=hijo.madre.id)
        else:
            registrar_log(
                usuario=request.user,
                accion="Formulario inválido al crear hijo",
                modelo="Hijo",
                objeto_id=None,
                detalles="El formulario no pasó la validación"
            )
    return render(request, 'pages/plantilla/crear_hijo.html', {'form': form})


@login_required
def ver_historial(request):
    role = request.user.profile.position_FK.permission_code

    if role not in ['ADMIN', 'GERENCIA']:
        registrar_log(
            usuario=request.user,
            accion="Acceso denegado a historial",
            modelo="Log",
            detalles=f"Rol {role} no tiene permiso para ver historial"
        )
        return HttpResponseForbidden("No tienes permiso para ver el historial.")

    registrar_log(
        usuario=request.user,
        accion="Acceso a historial de trazabilidad",
        modelo="Log",
        detalles="El usuario accedió al historial completo"
    )

    logs = Log.objects.all()
    return render(request, 'pages/plantilla/ver_historial.html', {'logs': logs})
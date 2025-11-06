from django.urls import path
from . import views
from .views import crear_ficha_medica, ver_pacientes, crear_hijo, ver_historial
from .views import exportar_trazabilidad_excel

urlpatterns = [
    path('ficha-madre/<int:madre_id>/', views.ficha_madre_detalle, name='ficha_madre_detalle'),
    path('crear/', crear_ficha_medica, name='crear_ficha_medica'),
    path('pacientes/', ver_pacientes, name='ver_pacientes'),
    path('hijo/crear/', crear_hijo, name='crear_hijo'),
    path('ficha/crear/<int:madre_id>/', views.crear_ficha_medica, name='crear_ficha_medica'),
    path('historial/', ver_historial, name='ver_historial'),
    path("trazabilidad/exportar/", exportar_trazabilidad_excel, name="exportar_trazabilidad"),
]

from django.urls import path
from .views import estadisticas_hospital, exportar_estadisticas_excel

urlpatterns = [
    path("", estadisticas_hospital, name="estadisticas_hospital"),
    path("exportar/", exportar_estadisticas_excel, name="exportar_estadisticas"),
]

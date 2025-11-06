from fichaMedicaApp.models import Log

def registrar_log(usuario, accion, modelo, objeto_id=None, detalles=""):
    Log.objects.create(
        usuario=usuario,
        accion=accion,
        modelo_afectado=modelo,
        objeto_id=objeto_id,
        detalles=detalles
    )

from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from django.contrib.auth.models import User
from fichaMedicaApp.models import Log

@receiver(post_save, sender=User)
def log_usuario_creado(sender, instance, created, **kwargs):
    if created:
        Log.objects.create(
            usuario=instance,
            accion="Registro de usuario",
            modelo_afectado="User",
            objeto_id=instance.id,
            detalles=f"Usuario {instance.username} creado"
        )

@receiver(post_delete, sender=User)
def log_usuario_eliminado(sender, instance, **kwargs):
    Log.objects.create(
        usuario=instance,
        accion="Eliminación de usuario",
        modelo_afectado="User",
        objeto_id=instance.id,
        detalles=f"Usuario {instance.username} eliminado"
    )

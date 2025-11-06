from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from UsuarioApp.models import Profile, Position
from django.contrib.auth.signals import user_logged_in, user_logged_out
from django.dispatch import receiver
from utils.logging import registrar_log  

@receiver(post_save, sender=User)
def crear_perfil_automatico(sender, instance, created, **kwargs):
    if created:
        perfil, _ = Profile.objects.get_or_create(user_FK=instance)
        try:
            paciente_position = Position.objects.get(permission_code='PACIENTE')
            perfil.position_FK = paciente_position
            perfil.save()
        except Position.DoesNotExist:
            pass



@receiver(user_logged_in)
def log_login(sender, request, user, **kwargs):
    registrar_log(
        usuario=user,
        accion="Inicio de sesión",
        modelo="Auth",
        detalles=f"Usuario {user.username} inició sesión"
    )

@receiver(user_logged_out)
def log_logout(sender, request, user, **kwargs):
    registrar_log(
        usuario=user,
        accion="Cierre de sesión",
        modelo="Auth",
        detalles=f"Usuario {user.username} cerró sesión"
    )

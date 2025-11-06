from django.apps import AppConfig

from django.apps import AppConfig

class UsuarioAppConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'UsuarioApp'

    def ready(self):
        import UsuarioApp.signals  


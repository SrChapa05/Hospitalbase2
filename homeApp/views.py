from django.views.generic import ListView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.models import User
from django.db.models import Q
from django.utils import timezone
from UsuarioApp.models import Profile
from fichaMedicaApp.models import Log  # o usa tu función registrar_log
from utils.logging import registrar_log  # si usas función personalizada

class HomeView(LoginRequiredMixin, ListView):
    model = User
    template_name = "pages/index.html"

    def get_queryset(self):
        role = self.request.user.profile.position_FK.permission_code
        if role in ['ADMIN', 'GERENCIA']:
            return User.objects.filter(Q(last_login__isnull=False)).order_by("-last_login")[:5]
        return User.objects.none()  # evita cargar datos para pacientes

    def get_template_names(self):
        role = self.request.user.profile.position_FK.permission_code

        if role == 'PACIENTE':
            return ['pages/plantilla/index_paciente.html']
        elif role in ['ADMIN', 'GERENCIA']:
            return ['pages/index.html']
        return ['403.html']


    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        # Agrega los usuarios activos al contexto
        recent_activity_cutoff = timezone.now() - timezone.timedelta(minutes=2)
        active_users = Profile.objects.filter(
            last_activity__gte=recent_activity_cutoff
        ).values_list("user_FK_id", flat=True)
        context["active_users"] = active_users

        # Trazabilidad: acceso al dashboard
        registrar_log(
            usuario=self.request.user,
            accion="Acceso al dashboard",
            modelo="User",
            detalles=f"Usuarios activos: {len(active_users)}"
        )
        if self.request.user.profile.position_FK.permission_code == 'PACIENTE':
            registrar_log(
                usuario=self.request.user,
                accion="Acceso a noticias hospitalarias",
                modelo="Dashboard",
                detalles="Vista con campañas y avisos"
            )

        return context

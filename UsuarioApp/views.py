from .forms import UserCreateForm, ProfileCreateForm, UserUpdateForm, ProfileUpdateForm
from django.views.generic import ListView, View
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.models import User
from django.shortcuts import redirect, render
from django.db.models import Q
from allauth.account.models import EmailAddress
from django.contrib import messages
from core.mixins import PermitsPositionMixin
from utils.logging import registrar_log  # Asegúrate de tener esta función disponible


class UserListView(LoginRequiredMixin, ListView):
    model = User
    template_name = "pages/usuarios/usuarios_lista.html"
    context_object_name = "users"
    paginate_by = 9

    def get_queryset(self):
        queryset = super().get_queryset().order_by("-id")
        search_query = self.request.GET.get("search")

        if search_query:
            registrar_log(
                usuario=self.request.user,
                accion="Búsqueda de usuarios",
                modelo="User",
                detalles=f"Término de búsqueda: '{search_query}'"
            )
            queryset = queryset.filter(
                Q(username__icontains=search_query)
                | Q(first_name__icontains=search_query)
                | Q(last_name__icontains=search_query)
            )
        else:
            registrar_log(
                usuario=self.request.user,
                accion="Acceso a lista de usuarios",
                modelo="User",
                detalles="Sin búsqueda aplicada"
            )
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        verification_users = []
        for user in context["users"]:
            verification = EmailAddress.objects.filter(
                user=user, verified=True
            ).exists()
            verification_users.append((user, verification))

        context["verification_users"] = verification_users
        context["placeholder"] = "Buscar por usuario, nombre o apellido "
        context["search_query"] = self.request.GET.get("search", "")
        return context


class UserCreateView(LoginRequiredMixin, PermitsPositionMixin, View):
    template_name = "pages/usuarios/registro_usuario.html"

    def get(self, request, *args, **kwargs):
        registrar_log(
            usuario=request.user,
            accion="Acceso a formulario de registro de usuario",
            modelo="User"
        )
        user_form = UserCreateForm()
        profile_form = ProfileCreateForm()
        context = {"user_form": user_form, "profile_form": profile_form}
        return render(request, self.template_name, context)

    def post(self, request, *args, **kwargs):
        user_form = UserCreateForm(request.POST)
        profile_form = ProfileCreateForm(request.POST, request.FILES)

        if user_form.is_valid() and profile_form.is_valid():
            user = user_form.save()
            profile_exists = hasattr(user, 'profile')

            if not profile_exists:
                profile = profile_form.save(commit=False)
                profile.user_FK = user
                profile.save()

                registrar_log(
                    usuario=request.user,
                    accion="Registro de nuevo usuario",
                    modelo="User",
                    objeto_id=user.id,
                    detalles=f"Usuario {user.username} creado con perfil"
                )
                messages.success(request, "Usuario creado con Éxito.")
            else:
                registrar_log(
                    usuario=request.user,
                    accion="Intento de registro duplicado",
                    modelo="User",
                    objeto_id=user.id,
                    detalles=f"Usuario {user.username} ya tenía perfil"
                )
                messages.warning(request, "Este usuario ya tiene un perfil.")

            return redirect("Register")

        registrar_log(
            usuario=request.user,
            accion="Formulario inválido en registro de usuario",
            modelo="User",
            detalles="Falló la validación de usuario o perfil"
        )

        context = {"user_form": user_form, "profile_form": profile_form}
        return render(request, self.template_name, context)


class ProfileUpdateView(LoginRequiredMixin, View):
    template_name = "pages/perfil/perfil.html"

    def get(self, request, *args, **kwargs):
        registrar_log(
            usuario=request.user,
            accion="Acceso a edición de perfil",
            modelo="Profile",
            objeto_id=request.user.id
        )
        user = request.user
        profile = user.profile
        user_form = UserUpdateForm
        
        return render(request, self.template_name, {
                'user_form': user_form,
                'profile': profile,})

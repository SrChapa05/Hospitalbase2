from django import forms
from django.contrib.auth.models import User
from .models import FichaMedica, Hijo

class FichaMedicaForm(forms.ModelForm):
    madre = forms.ModelChoiceField(
        queryset=User.objects.filter(profile__position_FK__permission_code='PACIENTE'),
        label="Seleccionar madre",
        widget=forms.Select(attrs={'class': 'select2 w-full ...'})
    )

    hijo = forms.ModelChoiceField(
        queryset=Hijo.objects.none(),  # se llenará dinámicamente
        required=False,
        label="Seleccionar hijo (opcional)",
        widget=forms.Select(attrs={'class': 'select2 w-full ...'})
    )

    def __init__(self, *args, **kwargs):
        madre_id = kwargs.pop('madre_id', None)
        super().__init__(*args, **kwargs)
        if madre_id:
            self.fields['hijo'].queryset = Hijo.objects.filter(madre_id=madre_id)

    class Meta:
        model = FichaMedica
        fields = ['madre', 'hijo', 'fecha', 'diagnostico', 'tratamiento', 'observaciones']

class HijoForm(forms.ModelForm):
    madre = forms.ModelChoiceField(
        queryset=User.objects.filter(profile__position_FK__permission_code='PACIENTE'),
        widget=forms.Select(attrs={
            'class': 'select2 w-full bg-gray-900 text-white rounded-md',
        })
    )

    class Meta:
        model = Hijo
        fields = ['madre', 'nombre', 'fecha_nacimiento', 'observaciones']

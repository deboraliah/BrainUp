from django import forms
from .models import Materia, Perfil


class MateriaForm(forms.ModelForm):
    class Meta:
        model = Materia
        fields = [
            'nome',
            'descricao',
            'dificuldade',
            'carga_horaria_desejada'
        ]


class PerfilForm(forms.ModelForm):
    class Meta:
        model = Perfil
        fields = ['foto']
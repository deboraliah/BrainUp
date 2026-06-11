from django.db import models
from django.contrib.auth.models import User


class Materia(models.Model):
    DIFICULDADE_CHOICES = [
        ('F', 'Fácil'),
        ('M', 'Médio'),
        ('D', 'Difícil'),
    ]

    usuario = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    nome = models.CharField(max_length=100, verbose_name='Nome da matéria')
    descricao = models.TextField(blank=True, verbose_name='Descrição')
    dificuldade = models.CharField(max_length=1, choices=DIFICULDADE_CHOICES, default='M')
    carga_horaria_desejada = models.PositiveIntegerField(
        help_text='Carga horária total desejada (horas)',
        default=40
    )

    def __str__(self):
        return self.nome


class Perfil(models.Model):
    usuario = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    foto = models.ImageField(
        upload_to='perfil/',
        blank=True,
        null=True
    )

    def __str__(self):
        return self.usuario.username
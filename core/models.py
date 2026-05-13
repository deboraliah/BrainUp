from django.db import models

class Materia(models.Model):
    DIFICULDADE_CHOICES = [
        ('F', 'Fácil'),
        ('M', 'Médio'),
        ('D', 'Difícil'),
    ]

    nome = models.CharField(max_length=100, verbose_name='Nome da matéria')
    descricao = models.TextField(blank=True, verbose_name='Descrição')
    dificuldade = models.CharField(max_length=1, choices=DIFICULDADE_CHOICES, default='M')
    carga_horaria_desejada = models.PositiveIntegerField(help_text='Carga horária total desejada (horas)', default=40)

    def __str__(self):
        return self.nome
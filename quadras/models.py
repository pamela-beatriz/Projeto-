from django.db import models
from django.contrib.auth.models import User


class Quadra(models.Model):
    nome = models.CharField(max_length=100)
    tipo_esporte = models.CharField(max_length=50)
    capacidade = models.PositiveIntegerField(default=20)
    ativa = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.nome} ({self.tipo_esporte})"


class Agendamento(models.Model):
    STATUS_CHOICES = [
        ("PENDENTE", "Pendente"),
        ("APROVADO", "Aprovado"),
        ("CANCELADO", "Cancelado"),
    ]

    quadra = models.ForeignKey(Quadra, on_delete=models.CASCADE, related_name="agendamentos")
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name="agendamentos")
    data = models.DateField()
    hora_inicio = models.TimeField()
    hora_fim = models.TimeField()
    finalidade = models.CharField(max_length=150)
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default="PENDENTE")
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["data", "hora_inicio"]

    def __str__(self):
        return f"{self.quadra.nome} - {self.data} ({self.hora_inicio} às {self.hora_fim})"

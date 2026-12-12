from django import forms
from .models import Agendamento

from django import forms
from django.core.exceptions import ValidationError
from .models import Agendamento


class AgendamentoForm(forms.ModelForm):
    class Meta:
        model = Agendamento
        fields = ["quadra", "data", "hora_inicio", "hora_fim", "finalidade"]
        widgets = {
            "data": forms.DateInput(attrs={"type": "date"}),
            "hora_inicio": forms.TimeInput(attrs={"type": "time"}),
            "hora_fim": forms.TimeInput(attrs={"type": "time"}),
        }

    def clean(self):
        cleaned_data = super().clean()
        quadra = cleaned_data.get("quadra")
        data = cleaned_data.get("data")
        hora_inicio = cleaned_data.get("hora_inicio")
        hora_fim = cleaned_data.get("hora_fim")

        if hora_inicio and hora_fim and hora_fim <= hora_inicio:
            raise ValidationError("O horário de término deve ser maior que o horário de início.")

        if quadra and data and hora_inicio and hora_fim:
            conflitos = Agendamento.objects.filter(
                quadra=quadra,
                data=data,
                hora_inicio__lt=hora_fim,
                hora_fim__gt=hora_inicio,
            ).exclude(status="CANCELADO")

            if conflitos.exists():
                raise ValidationError("Já existe um agendamento para esta quadra nesse horário.")

        return cleaned_data
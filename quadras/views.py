from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Quadra
from .forms import AgendamentoForm


def lista_quadras(request):
    quadras = Quadra.objects.filter(ativa=True)
    return render(request, "quadras/lista_quadras.html", {"quadras": quadras})


@login_required
def criar_agendamento(request):
    if request.method == "POST":
        form = AgendamentoForm(request.POST)
        if form.is_valid():
            agendamento = form.save(commit=False)
            agendamento.usuario = request.user
            agendamento.save()
            return redirect("lista_quadras")
    else:
        form = AgendamentoForm()

    return render(request, "quadras/agendar.html", {"form": form})     

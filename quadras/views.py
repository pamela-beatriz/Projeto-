from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.utils import timezone
from .models import Quadra, Agendamento
from .forms import AgendamentoForm
from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST


def cadastro(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            login(request, usuario)
            return redirect("lista_quadras")
    else:
        form = UserCreationForm()
    return render(request, "quadras/cadastro.html", {"form": form})


def lista_quadras(request):
    quadras = Quadra.objects.filter(ativa=True)
    hoje = timezone.localdate()
    agendamentos_reservados = Agendamento.objects.filter(
        data__gte=hoje
    ).exclude(status="CANCELADO").select_related("quadra", "usuario")

    return render(
        request,
        "quadras/lista_quadras.html",
        {
            "quadras": quadras,
            "agendamentos_reservados": agendamentos_reservados,
        },
    )

@login_required
def criar_agendamento(request):
    if request.method == "POST":
        form = AgendamentoForm(request.POST)
        if form.is_valid():
            agendamento = form.save(commit=False)
            agendamento.usuario = request.user
            agendamento.save()
            return redirect("meus_agendamentos")
    else:
        form = AgendamentoForm()

    return render(request, "quadras/agendar.html", {"form": form})


@login_required
def meus_agendamentos(request):
    agendamentos = Agendamento.objects.filter(usuario=request.user)
    return render(request, "quadras/meus_agendamentos.html", {"agendamentos": agendamentos})


@login_required
def cancelar_agendamento(request, agendamento_id):
    agendamento = get_object_or_404(Agendamento, id=agendamento_id, usuario=request.user)
    if request.method == "POST":
        agendamento.status = "CANCELADO"
        agendamento.save()
    return redirect("meus_agendamentos")

def home(request):
    return render(request, "quadras/home.html")


@staff_member_required
def gerenciar_agendamentos(request):
    status_filtro = request.GET.get("status", "")
    agendamentos = Agendamento.objects.select_related("quadra", "usuario").order_by("data", "hora_inicio")

    if status_filtro:
        agendamentos = agendamentos.filter(status=status_filtro)

    return render(request, "quadras/gerenciar_agendamentos.html", {
        "agendamentos": agendamentos,
        "status_filtro": status_filtro,
    })

@staff_member_required
@require_POST
def alterar_status_agendamento(request, agendamento_id, acao):
    agendamento = get_object_or_404(Agendamento, id=agendamento_id)

    if acao == "aprovar":
        agendamento.status = "APROVADO"
        agendamento.save()
    elif acao == "recusar":
        agendamento.status = "CANCELADO"
        agendamento.save()

    return redirect("gerenciar_agendamentos")
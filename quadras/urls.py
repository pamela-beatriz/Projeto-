from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("quadras/", views.lista_quadras, name="lista_quadras"),
    path("agendar/", views.criar_agendamento, name="criar_agendamento"),
    path("meus-agendamentos/", views.meus_agendamentos, name="meus_agendamentos"),
    path("agendamentos/<int:agendamento_id>/cancelar/", views.cancelar_agendamento, name="cancelar_agendamento"),
    path("cadastro/", views.cadastro, name="cadastro"),
]
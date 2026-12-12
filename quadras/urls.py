from django.urls import path
from . import views

urlpatterns = [
    path("", views.lista_quadras, name="lista_quadras"),
    path("agendar/", views.criar_agendamento, name="criar_agendamento"),
    path("meus-agendamentos/", views.meus_agendamentos, name="meus_agendamentos"),
    path("cancelar/<int:agendamento_id>/", views.cancelar_agendamento, name="cancelar_agendamento"),
]
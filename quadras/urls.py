from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path("", views.lista_quadras, name="lista_quadras"),
    path("agendar/", views.criar_agendamento, name="criar_agendamento"),
    path("meus-agendamentos/", views.meus_agendamentos, name="meus_agendamentos"),
    path("cancelar/<int:agendamento_id>/", views.cancelar_agendamento, name="cancelar_agendamento"),
    path("login/", auth_views.LoginView.as_view(template_name="quadras/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("cadastro/", views.cadastro, name="cadastro"),
]
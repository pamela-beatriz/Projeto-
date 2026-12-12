# Sistema de Agendamento de Quadras — IFRN

Aplicação web desenvolvida em **Django** para gerenciar o agendamento de quadras esportivas no ambiente institucional do **IFRN**, com autenticação de usuários, controle de acesso para a equipe de Educação Física (bolsistas e estagiários), validação de conflitos de horário e gestão de status das reservas.

## Funcionalidades

* **Catálogo de Quadras:** visualização das quadras disponíveis no campus.
* **Agendamento de Horários:** criação de reservas com data, horário inicial/final e verificação de conflito de horários.
* **Acompanhamento do Usuário:** listagem das próprias reservas e opção de cancelar agendamentos.
* **Gestão pela Equipe (`is_staff`):** acesso restrito a bolsistas e estagiários da Educação Física para visualizar, aprovar ou recusar/cancelar solicitações.
* **Filtro por Status:** visualização filtrada por **Todos**, **Pendentes**, **Aprovados** e **Cancelados**.
* **Identidade Institucional:** interface com paleta verde, branca e vermelha inspirada no IFRN.

## Tecnologias Utilizadas

* **Python** 3.14
* **Django** 6.1.4
* **SQLite** (banco de dados padrão para desenvolvimento)
* **HTML / CSS**

## Como Executar o Projeto Localmente

### 1. Clonar o repositório e acessar a pasta
```bash
git clone <URL_DO_SEU_REPOSITORIO>
cd Projeto-
Almoxarifado

Aluno: Alison Nunes Machado
Turma: Vespertino
==========

Sobre o projeto: Este projeto controla o estoque de produtos de uma unidade, permitindo consultar produtos, registrar entradas e saídas, solicitar reposições e calcular o valor total do estoque. Também conta com um sistema de usuários, papéis, permissões e controle de acesso por login. Nesta etapa, o sistema foi transformado em uma API utilizando Python e FastAPI.

Organização do projeto:

produtos/: arquivos relacionados aos produtos e ao almoxarifado.
usuarios/: cadastro de usuários, papéis, permissões e controle de acesso.
testes/: arquivos utilizados para testar o funcionamento do sistema.
api/: dependências e tratamento de erros da API.
main.py: inicialização da API.
requirements.txt: dependências necessárias para executar o projeto.
solicitacoes/: gerenciamento das solicitações de compra.
==============================
Como instalar as dependências

Os comandos devem ser executados na pasta principal do projeto.

python -m venv .venv

No Windows, ative o ambiente virtual:

.\.venv\Scripts\Activate.ps1

Instale as dependências:

python -m pip install -r requirements.txt

Como executar a API

uvicorn main:app --reload

Para acessar a documentação interativa, abra:

http://127.0.0.1:8000/docs
==========================
Como executar os testes: Os comandos devem ser executados na pasta principal do projeto.

python -m testes.teste_almoxarifado
python -m testes.teste_usuario
python -m testes.teste_controle_acesso
python -m testes.teste_api
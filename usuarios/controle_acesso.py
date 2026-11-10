
# controle_acesso.py — a classe ControleAcesso guarda os usuários e cuida do login
# É a mesma ideia da Almoxarifado: uma classe que guarda uma lista de objetos.

import secrets

from usuarios.papeis import papeis_validos


# A mesma mensagem para matrícula que não existe e senha errada:
# se fossem diferentes, daria para descobrir quais matrículas existem.
CREDENCIAL_INVALIDA = "Matrícula ou senha inválida."


class ControleAcesso:

    # Construtor: começa sem usuários e sem ninguém logado
    def __init__(self):
        self.usuarios = []
        self.sessoes = {}  # token → matrícula de quem está logado

    # Devolve o Usuario com essa matrícula, ou None
    def buscar(self, matricula):
        for u in self.usuarios:
            if u.matricula == matricula:
                return u

        return None

    # Guarda um usuário novo; False se a matrícula já existe
    def cadastrar(self, usuario):
        achado = self.buscar(usuario.matricula)

        if achado is not None:
            return False

        self.usuarios.append(usuario)
        return True
    
    # Faz o login e devolve um token se as credenciais forem válidas
    def entrar(self, matricula, senha):
        usuario = self.buscar(matricula)

        # Confere se o usuário existe, está ativo e tem a senha correta
        if usuario is None:
            return None

        if usuario.situacao != "ativo":
            return None

        if not usuario.conferir_senha(senha):
            return None

        # Cria um token de acesso
        token = secrets.token_hex(16)

        # Guarda o token relacionado à matrícula
        self.sessoes[token] = matricula

        return token


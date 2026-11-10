
# usuario.py — a classe Usuario: quem é a pessoa e o que ela pode fazer
# A senha nunca fica guardada como foi digitada: guardamos só o resumo (hash).

import hashlib
import secrets

from usuarios.papeis import PERMISSOES


class Usuario:

    # Construtor: matrícula, nome, senha e a lista de papéis
    def __init__(self, matricula, nome, senha, papeis, supervisor=None):
        self.matricula = matricula
        self.nome = nome
        self.papeis = papeis
        self.supervisor = supervisor
        self.situacao = "ativo"

        # Atributos internos para proteger a senha
        self._sal = secrets.token_hex(8)
        self._senha_hash = self._resumir(senha)

    # Transforma a senha em um resumo que não dá para desfazer
    def _resumir(self, senha):
        texto = (self._sal + senha).encode("utf-8")
        return hashlib.sha256(texto).hexdigest()

    # Confere se a senha digitada está correta
    def conferir_senha(self, senha):
        return self._resumir(senha) == self._senha_hash

    # True se a pessoa tem esse papel
    def tem_papel(self, papel):
        return papel in self.papeis

    # Verifica se a pessoa possui determinada permissão
    def pode(self, permissao):
        # Usuários que não estão ativos não podem fazer nada
        if self.situacao != "ativo":
            return False

        # Percorre todos os papéis da pessoa
        for papel in self.papeis:
            # Verifica as permissões daquele papel
            if permissao in PERMISSOES[papel]:
                return True

        return False

    # Retorna todas as permissões da pessoa, sem repetir
    def permissoes(self):
        lista = []

        # Percorre todos os papéis da pessoa
        for papel in self.papeis:
            # Percorre as permissões de cada papel
            for permissao in PERMISSOES[papel]:
                # Adiciona somente se ainda não estiver na lista
                if permissao not in lista:
                    lista.append(permissao)

        return lista
    
    # Troca a senha somente se a senha atual estiver correta
    def trocar_senha(self, atual, nova):
        # Confere se a senha atual está correta
        if self.conferir_senha(atual):
            # Gera um novo sal para a nova senha
            self._sal = secrets.token_hex(8)

            # Guarda somente o resumo da nova senha
            self._senha_hash = self._resumir(nova)

            return True

        return False

    # Retorna os dados do usuário em formato de dicionário
    def para_dicionario(self):
        return {
            "matricula": self.matricula,
            "nome": self.nome,
            "papeis": self.papeis,
            "permissoes": self.permissoes(),
            "supervisor": self.supervisor,
            "situacao": self.situacao
        }

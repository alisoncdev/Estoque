
# almoxarifado.py — a classe Almoxarifado guarda os produtos de uma unidade

class Almoxarifado:
    # Construtor: o almoxarifado nasce com o nome da unidade e sem produtos
    def __init__(self, unidade):
        self.unidade = unidade
        self.produtos = []

    # Guarda um objeto Produto no fim da lista
    def adicionar(self, produto):
        self.produtos.append(produto)

    # Conta quantos produtos estão em falta
    def contar_em_falta(self):
        total = 0
        for p in self.produtos:
            if p.situacao() == "Em falta":
                total = total + 1
        return total

    # Busca um produto pelo código
    def buscar(self, codigo):
        for p in self.produtos:
            if p.codigo == codigo:
                return p
        return None

    # Registra a entrada
    def entrada(self, codigo, qtd):
        p = self.buscar(codigo)

        if p is None:
            return False

        p.entrada(qtd)
        return True

    # Registra a saída
    def saida(self, codigo, qtd):
        p = self.buscar(codigo)

        if p is None:
            return False

        return p.saida(qtd)

    # Lista com os dados dos produtos
    def listar(self):
        lista = []
        for p in self.produtos:
            lista.append(p.listar_produtos())
        return lista

    # Solicitação de compra aos produtos para reposição
    def solicitacao_compra(self):
        lista = []
        for p in self.produtos:
            if p.situacao() != "OK":
                item = {
                    "codigo": p.codigo,
                    "nome": p.nome,
                    "situacao": p.situacao()
                }
                lista.append(item)
        return lista

    # Calcula o valor total do estoque
    def valor_estoque(self):
        total = 0
        for p in self.produtos:
            total = total + p.quantidade * p.preco
        return total

    # Resumo do almoxarifado
    def para_dicionario(self):
        return {
            "unidade": self.unidade,
            "total_produtos": len(self.produtos),
            "produtos": self.listar()
        }

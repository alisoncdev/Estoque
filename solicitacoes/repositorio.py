
# solicitacoes/repositorio.py — onde as solicitações ficam guardadas

_pedidos = []


# Próximo número no formato do sistema
def proximo_numero():
    return "2026-" + str(len(_pedidos) + 1).zfill(4)


# Devolve a solicitação ou None
def buscar(numero):
    for p in _pedidos:
        if p.numero == numero:
            return p
    return None


# Devolve todas as solicitações
def listar():
    return _pedidos


# Guarda uma solicitação nova
def salvar(pedido):
    _pedidos.append(pedido)

from produto import Produto

p1 = Produto()
p1.nome = "PlayStation"
p1.quantidade = 12
p1.codigo = 67
p1.preco = 3500.00
p1.tipo = "Video Game"

p2 = Produto()
p2.nome = "GTA IV"
p2.quantidade = 11
p2.codigo = 69
p2.preco = 449.90
p2.tipo = "Jogo Virtual"

print(p1.listar_produtos())
print(p2.listar_produtos())

p1.entrada(30)
print(p1.listar_produtos())

p1.saida(15)
print(p1.listar_produtos())

if p1.saida(100):
    print("Saida registrada")
else:
    print("Saida recusada")

print(p1.quantidade)

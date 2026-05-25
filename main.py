#1.dados
pedidos=[
    [1, "Mouse e teclado", 10000, 129.98, "entregue"],
    [2, "Aparador de cerca-viva", 500, 279.90, "entregue"],
    [3, "Headset", 100, 120.79, "entregue"],
    [4, "Bateria para Iphone", 50, 52.99, "entregue"],
    [5, "Banqueta", 500, 49.43, "pendente"],
    [6, "Alicate Universal", 5000, 48.93, "entregue"],
    [7, "Mini-Liquidificador", 100, 182.04, "entregue"],
    [8, "Cortador de Tubos", 500, 48.90, "entregue"],
    [9, "Soprador de Folhas", 500, 897.28, "pendente"],
    [10, "Jogo Soquetes Sextavados", 10000, 133.25, "entregue"],
    [11, "Jogo de Chaves Hexagonais", 1000, 35.90, "entregue"],
    [12, "Soprador Térmico", 10000, 160.00, "entregue"],
    [13, "Trena de Fibra Longa", 500, 63.95, "pendente"],
    [14, "Vassoura Para Lavar Placa Solar", 10000, 110.92, "pendente"],
    [15, "Jogo de Chave Biela", 10000, 288.53, "pendente"],
]

#2.variaveis
total_pedidos = 0
entregues = 0
pendentes = 0
valor_entregue = 0
valor_pendente = 0
produtos = {}

#3.tratamento
for pedido in pedidos:

    produtos[pedido[1]] = produtos.get(pedido[1], 0) + pedido[2]

    if pedido[4]=="entregue":
        entregues = entregues + 1
        valor_entregue = valor_entregue + (pedido[2] * pedido[3])

    elif pedido[4]=="pendente":
        pendentes = pendentes + 1
        valor_pendente = valor_pendente + (pedido[2] * pedido[3])

total_pedidos = entregues + pendentes

valor_total = valor_entregue + valor_pendente

mais_vendido = max(produtos, key=produtos.get)

#4.relatorio
print("=" * 35)
print("====    RELATÓRIO DE VENDAS    ====")
print("=" * 35)
print(f"Total de pedidos: {total_pedidos}")
print(f"Pedidos entregues: {entregues}, Valor: R$ {valor_entregue:,.2f}")
print(f"Pedidos pendentes: {pendentes}, Valor: R$ {valor_pendente:,.2f}")
print(f"Valor total: R$ {valor_total:,.2f}")
print(f"Produto mais vendido: {mais_vendido}, {produtos[mais_vendido]} Unidades")
def calcular_valor_total(preco, quantidade):
    return preco * quantidade

print("NOVA FUNCIONALIDADE: CÁLCULO DE ESTOQUE")

preco = 10.00
quantidade = 5

total = calcular_valor_total(preco, quantidade)

print("Valor total do estoque: R$", total)
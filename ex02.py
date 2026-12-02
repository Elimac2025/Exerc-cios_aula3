# Ex 2) Indicadores da lista de vendas

vendas = [150, 350, 280, 500, 720]

total = sum(vendas)
media = total / len(vendas)
maior = max(vendas)
menor = min(vendas)

print("Vendas:", vendas)
print(f"Valor total das vendas: R$ {total:.2f}")
print(f"Valor médio das vendas: R$ {media:.2f}")
print(f"Maior valor de venda:   R$ {maior:.2f}")
print(f"Menor valor de venda:   R$ {menor:.2f}")
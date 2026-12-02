# Ex 7) Totais a partir da lista de dicionários (dados de exemplo da atividade anterior)

vendas = [
    {"produto": "Sensor de temperatura", "quantidade": 10, "preco": 45.90},
    {"produto": "Motor elétrico", "quantidade": 2, "preco": 850.00},
    {"produto": "Inversor de frequência", "quantidade": 3, "preco": 1200.50},
]

faturamento_total = 0
quantidade_total = 0

print("Valor total de cada venda:")
for venda in vendas:
    total_venda = venda["quantidade"] * venda["preco"]
    faturamento_total += total_venda
    quantidade_total += venda["quantidade"]
    print(f"  {venda['produto']}: {venda['quantidade']} x R$ {venda['preco']:.2f} "
          f"= R$ {total_venda:.2f}")

print(f"\nFaturamento total da empresa: R$ {faturamento_total:.2f}")
print(f"Quantidade total de produtos vendidos: {quantidade_total}")
# Ex 3) Vendas que atingiram a meta comercial de R$ 500,00

vendas = [150, 350, 280, 500, 720]
META = 500

atingiram = []
nao_atingiram = []

for venda in vendas:
    if venda >= META:
        atingiram.append(venda)
    else:
        nao_atingiram.append(venda)

quantidade = len(atingiram)
percentual = quantidade / len(vendas) * 100

print(f"Meta comercial: R$ {META:.2f} por venda\n")

print("Vendas que atingiram a meta:")
for venda in atingiram:
    print(f"  R$ {venda:.2f}")

print("\nVendas que NÃO atingiram a meta:")
for venda in nao_atingiram:
    print(f"  R$ {venda:.2f}")

print(f"\nQuantidade de vendas que atingiram a meta: {quantidade}")
print(f"Percentual de vendas que atingiram a meta: {percentual:.1f}%")
# Ex 1) Cadastro de cinco vendas em uma lista


def ler_valor(mensagem):
    """Lê um número positivo do usuário (aceita vírgula ou ponto)."""
    while True:
        texto = input(mensagem).strip().replace(",", ".")
        try:
            valor = float(texto)
        except ValueError:
            print("Valor inválido. Digite um número, por exemplo 150 ou 150,50.")
            continue
        if valor < 0:
            print("O valor não pode ser negativo.")
            continue
        return valor


vendas = []

for i in range(1, 6):
    valor = ler_valor(f"Digite o valor da venda {i}: R$ ")
    vendas.append(valor)

print("\nVendas cadastradas:")
for i, valor in enumerate(vendas, start=1):
    print(f"  Venda {i}: R$ {valor:.2f}")

print(f"\nQuantidade de vendas realizadas: {len(vendas)}")
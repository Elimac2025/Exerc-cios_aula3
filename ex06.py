# Ex 6) Cadastro de três vendas (dicionário) armazenadas em uma lista


def ler_float(mensagem):
    while True:
        texto = input(mensagem).strip().replace(",", ".")
        try:
            valor = float(texto)
        except ValueError:
            print("Valor inválido. Digite um número, por exemplo 49,90.")
            continue
        if valor < 0:
            print("O valor não pode ser negativo.")
            continue
        return valor


def ler_int(mensagem):
    while True:
        texto = input(mensagem).strip()
        try:
            valor = int(texto)
        except ValueError:
            print("Valor inválido. Digite um número inteiro.")
            continue
        if valor <= 0:
            print("A quantidade deve ser maior que zero.")
            continue
        return valor


vendas = []

for i in range(1, 4):
    print(f"\n--- Venda {i} ---")
    venda = {
        "produto": input("Nome do produto: ").strip(),
        "quantidade": ler_int("Quantidade vendida: "),
        "preco": ler_float("Preço unitário: R$ "),
    }
    vendas.append(venda)

print("\nVendas cadastradas:")
for i, venda in enumerate(vendas, start=1):
    print(f"  Venda {i}: {venda['produto']} | "
          f"Quantidade: {venda['quantidade']} | "
          f"Preço unitário: R$ {venda['preco']:.2f}")
        
# Ex 5) Cadastro de um produto em um dicionário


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
        if valor < 0:
            print("O valor não pode ser negativo.")
            continue
        return valor


produto = {
    "codigo": input("Código do produto: ").strip(),
    "nome": input("Nome do produto: ").strip(),
    "categoria": input("Categoria: ").strip(),
    "preco_unitario": ler_float("Preço unitário: R$ "),
    "estoque": ler_int("Quantidade em estoque: "),
}

print("\nDados cadastrados:")
print(f"  Código:             {produto['codigo']}")
print(f"  Nome:               {produto['nome']}")
print(f"  Categoria:          {produto['categoria']}")
print(f"  Preço unitário:     R$ {produto['preco_unitario']:.2f}")
print(f"  Quantidade estoque: {produto['estoque']}")
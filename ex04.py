# Ex 4) Categorias fixas de produtos armazenadas em uma tupla

categorias = (
    "Sensores",
    "Motores elétricos",
    "Controladores industriais",
    "Inversores de frequência",
    "Equipamentos de automação",
)

print("Categorias disponíveis:")
for indice, categoria in enumerate(categorias):
    print(f"  [{indice}] {categoria}")

texto = input("\nInforme o índice da categoria desejada: ").strip()

try:
    indice = int(texto)
except ValueError:
    print("Índice inválido: digite um número inteiro.")
else:
    if 0 <= indice < len(categorias):
        print(f"Categoria selecionada: {categorias[indice]}")
    else:
        print(f"Índice inválido: informe um valor entre 0 e {len(categorias) - 1}.")
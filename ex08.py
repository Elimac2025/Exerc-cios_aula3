# Ex 8) Funções reutilizáveis para a lista de vendas


def calcular_faturamento(vendas):
    """Retorna o faturamento total (quantidade x preço de cada venda)."""
    total = 0
    for venda in vendas:
        total += venda["quantidade"] * venda["preco"]
    return total


def calcular_quantidade(vendas):
    """Retorna a quantidade total de produtos vendidos."""
    total = 0
    for venda in vendas:
        total += venda["quantidade"]
    return total


def calcular_ticket_medio(vendas):
    """Retorna o valor médio por registro de venda."""
    if len(vendas) == 0:
        return 0
    return calcular_faturamento(vendas) / len(vendas)


if __name__ == "__main__":
    vendas = [
        {"produto": "Sensor de temperatura", "quantidade": 10, "preco": 45.90},
        {"produto": "Motor elétrico", "quantidade": 2, "preco": 850.00},
        {"produto": "Inversor de frequência", "quantidade": 3, "preco": 1200.50},
    ]

    print(f"Faturamento total: R$ {calcular_faturamento(vendas):.2f}")
    print(f"Quantidade total de produtos: {calcular_quantidade(vendas)}")
    print(f"Ticket médio por venda: R$ {calcular_ticket_medio(vendas):.2f}")
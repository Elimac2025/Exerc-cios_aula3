# Ex 9) Função que identifica o registro de venda de maior valor financeiro


def identificar_maior_venda(vendas):
    """Retorna (nome do produto, valor total) da maior venda."""
    if len(vendas) == 0:
        return None, 0

    produto_maior = None
    valor_maior = 0

    for venda in vendas:
        valor = venda["quantidade"] * venda["preco"]
        if valor > valor_maior:
            valor_maior = valor
            produto_maior = venda["produto"]

    return produto_maior, valor_maior


if __name__ == "__main__":
    vendas = [
        {"produto": "Sensor de temperatura", "quantidade": 10, "preco": 45.90},
        {"produto": "Motor elétrico", "quantidade": 2, "preco": 850.00},
        {"produto": "Inversor de frequência", "quantidade": 3, "preco": 1200.50},
    ]

    produto, valor = identificar_maior_venda(vendas)
    print(f"Produto associado à maior venda: {produto}")
    print(f"Valor total dessa venda: R$ {valor:.2f}")
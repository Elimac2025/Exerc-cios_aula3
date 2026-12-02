# Ex 10) Relatório gerencial usando as funções dos exercícios 8 e 9

from ex08 import (
    calcular_faturamento,
    calcular_quantidade,
    calcular_ticket_medio,
)
from ex09 import identificar_maior_venda

vendas = [
    {"produto": "Sensor de temperatura", "quantidade": 10, "preco": 45.90},
    {"produto": "Motor elétrico", "quantidade": 2, "preco": 850.00},
    {"produto": "Inversor de frequência", "quantidade": 3, "preco": 1200.50},
]

produto_maior, valor_maior = identificar_maior_venda(vendas)

print("=" * 45)
print("          RELATÓRIO GERENCIAL DE VENDAS")
print("=" * 45)
print(f"Quantidade de vendas realizadas:   {len(vendas)}")
print(f"Quantidade total de produtos:      {calcular_quantidade(vendas)}")
print(f"Faturamento total:                 R$ {calcular_faturamento(vendas):.2f}")
print(f"Ticket médio por registro de venda: R$ {calcular_ticket_medio(vendas):.2f}")
print(f"Produto associado à maior venda:   {produto_maior}")
print(f"Valor da maior venda:              R$ {valor_maior:.2f}")
print("=" * 45)
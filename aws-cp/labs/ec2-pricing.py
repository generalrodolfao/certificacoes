"""Lab EC2 Pricing — compara os 4 modelos de preço do EC2.

Script puramente educacional: NAO cria nenhum recurso. Usa valores ficticios
(por hora, por instancia) apenas para fixar o conceito da prova.

Custos/hora de exemplo (ficticios):
  On-Demand       = R$ 0,50/h
  Reserved        = R$ 0,14/h (ate 72% de desconto vs On-Demand)
  Savings Plans   = R$ 0,14/h (mesmo desconto, porem mais flexivel)
  Spot            = R$ 0,05/h (ate 90% de desconto, porem interrompivel)
"""

HOURS_PER_MONTH = 730  # 730h por mes (media AWS)

# Modelo, custo/hora ficticio, perfil de uso
PRICING_MODELS = [
    ("On-Demand", 0.50, "Carga imprevisivel, testes"),
    ("Reserved (1 ano)", 0.14, "Carga previsivel e estavel"),
    ("Savings Plans", 0.14, "Compromisso de R$/h, flexivel"),
    ("Spot", 0.05, "Carga tolerante a interrupcao (batch)"),
]


def monthly_cost(cost_per_hour: float, instances: int) -> float:
    return cost_per_hour * HOURS_PER_MONTH * instances


def main() -> None:
    instances = 2

    print("=" * 74)
    print("COMPARATIVO DE PRECO EC2 — CLF-C02 (valores ficticios de exemplo)")
    print("=" * 74)
    print(f"Cenario: {instances} instancias t3.micro, 730h/mes, custos R$ ficticios\n")
    print(f"{'Modelo':<22}{'R$/h':>8}{'R$/mes':>12}  Perfil de uso")
    print("-" * 74)

    for name, rate, use_case in PRICING_MODELS:
        total = monthly_cost(rate, instances)
        print(f"{name:<22}{rate:>8.2f}{total:>12.2f}  {use_case}")

    print("-" * 74)
    on_demand = monthly_cost(PRICING_MODELS[0][1], instances)
    spot = monthly_cost(PRICING_MODELS[3][1], instances)
    print(f"Economia Spot vs On-Demand neste exemplo: R$ {on_demand - spot:.2f}/mes")

    print("\nRegra de ouro da prova:")
    print("  - Intermitente/imprevisivel  -> On-Demand")
    print("  - Previsivel/estavel         -> Reserved / Savings Plans")
    print("  - Interrompivel/batch        -> Spot")


if __name__ == "__main__":
    main()

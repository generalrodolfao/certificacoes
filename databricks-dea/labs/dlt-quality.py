"""Lab: Qualidade de dados em Lakeflow Spark Declarative Pipelines
(ex-Delta Live Tables / DLT) — D3 Transformation & Modeling.

Fixa o conceito de EXPECTATIVAS (expectations) e dos objetos
STREAMING TABLE / MATERIALIZED VIEW da versao 04/05/2026.
Script educacional (imprime o conceito e os trechos SQL).
"""


def main() -> None:
    print("=" * 74)
    print("  LAKEFLOW SPARK DECLARATIVE PIPELINES (ex-DLT) — Qualidade")
    print("  Prova: D3 Transformation & Modeling (22%)")
    print("=" * 74)

    print("\n  O motor do pipeline declarativo gerencia dependencias, ordem de")
    print("  execucao, checkpoints E QUALIDADE dos dados — voce declara o resultado.")

    print("\n" + "-" * 74)
    print("  OBJETOS")
    print("-" * 74)
    print(
        "  STREAMING TABLE   : processamento INCREMENTAL (streaming).\n"
        "                      CREATE OR REFRESH STREAMING TABLE ...\n"
        "  MATERIALIZED VIEW : computada em BATCH / full refresh.\n"
        "                      CREATE OR REFRESH MATERIALIZED VIEW ...\n"
        "  VIEW              : transformacao sem materializar.\n"
        "  -> Regra: agregado Gold em batch = MATERIALIZED VIEW;\n"
        "     ingestao/limpeza incremental = STREAMING TABLE.\n"
    )

    print("-" * 74)
    print("  EXPECTATIVAS DE QUALIDADE (expectations)")
    print("-" * 74)
    sql = """CREATE OR REFRESH STREAMING TABLE main.default.silver_orders;

CREATE OR REFRESH STREAMING TABLE main.default.silver_orders (
  CONSTRAINT valid_amount EXPECT (amount > 0)        ON VIOLATION DROP ROW,
  CONSTRAINT valid_date   EXPECT (order_date IS NOT NULL)
)
AS
  SELECT order_id, order_date, amount
  FROM stream(main.default.bronze_orders);"""
    print(sql)

    print("\n  Acoes ao violar a expectativa (ON VIOLATION):")
    acoes = [
        ("(nenhuma clausula — padrao)", "WARN  — registra no event log e MANTEM a linha"),
        ("ON VIOLATION DROP ROW", "remove a linha que violou"),
        ("ON VIOLATION FAIL UPDATE", "FALHA o pipeline/update"),
    ]
    for clausula, efeito in acoes:
        print(f"    {clausula:<34} -> {efeito}")

    print(
        "\n  Equivalente em Python (PySpark):\n"
        "    import dlt\n"
        "    @dlt.expect(\"valid_amount\", \"amount > 0\")\n"
        "    @dlt.expect_or_drop(\"valid_date\", \"order_date IS NOT NULL\")\n"
        "    def silver_orders():\n"
        "        return spark.table('main.default.bronze_orders')\n"
    )

    print("=" * 74)
    print("  DICA DE PROVA")
    print("=" * 74)
    print(
        "  * Padrao de violacao e WARN (nao falha o pipeline).\n"
        "  * 'a linha invalida precisa sumir'      -> ON VIOLATION DROP ROW.\n"
        "  * 'dado invalido nao pode entrar'       -> ON VIOLATION FAIL UPDATE.\n"
        "  * CDC nativo em pipelines declarativos: APPLY CHANGES INTO.\n"
        "  * Nome 2026: NAO escreva 'Delta Live Tables' na resposta —\n"
        "    use Lakeflow Spark Declarative Pipelines (ex-DLT).\n"
    )


if __name__ == "__main__":
    main()

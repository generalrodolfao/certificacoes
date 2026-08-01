"""Lab: Auto Loader vs COPY INTO — D2 Data Ingestion and Loading.

Comparativo educacional (NAO cria recursos). Fixa a escolha do metodo
de ingestao — um dos pontos mais cobrados em questao de cenario na
versao 04/05/2026 do exame.
"""

# (metodo, quando usar, exemplo de sintaxe)
METODOS = [
    (
        "AUTO LOADER",
        "Arquivos novos chegam continuamente em cloud storage; "
        "schema evolui; baixa latencia; JSON/semiestruturado.",
        'spark.readStream.format("cloudFiles")'
        "\n           .option(\"cloudFiles.format\", \"json\")"
        "\n           .load(\"/tmp/landing\")",
    ),
    (
        "COPY INTO",
        "Carga em lote (backfill) de volume grande via SQL; "
        "re-execucao idempotente sem duplicar dados.",
        "COPY INTO main.default.orders\n"
        "FROM '/tmp/landing/orders/'\n"
        "FILEFORMAT = CSV\n"
        "FORMAT_OPTIONS ('header' = 'true')",
    ),
    (
        "LAKEFLOW CONNECT",
        "Fonte corporativa/SaaS (Salesforce, SQL Server, Workday, "
        "ServiceNow). NAO e para arquivos em cloud storage.",
        "Conector managed configurado na UI do workspace;\n"
        "os dados chegam em tabela governada por Unity Catalog.",
    ),
]


def main() -> None:
    print("=" * 74)
    print("  AUTO LOADER  x  COPY INTO  x  LAKEFLOW CONNECT — DEA 2026")
    print("  Prova: domínio 'Data Ingestion and Loading' (21%)")
    print("=" * 74)

    for nome, uso, sintaxe in METODOS:
        print(f"\n### {nome}")
        print(f"  Quando usar : {uso}")
        print(f"  Exemplo     :\n    {sintaxe}")

    print("\n" + "-" * 74)
    print("TABELA DECISÃO — palavra-chave do enunciado -> método:")
    print("-" * 74)
    decisao = [
        ("arquivos chegam continuamente / schema evolui / streaming", "Auto Loader"),
        ("lote / backfill / idempotente / SQL sobre arquivos", "COPY INTO"),
        ("Salesforce / SQL Server / Workday / SaaS corporativo", "Lakeflow Connect"),
        ("JDBC / REST / fonte customizada", "notebook + JDBC/ODBC (orquestrado por Lakeflow Jobs)"),
    ]
    for chave, resposta in decisao:
        print(f"  {chave:<64} -> {resposta}")

    print(
        "\n" + "-" * 74
        + "\nRECADOS DA PROVA\n"
        + "-" * 74
        + "\n  * schemaEvolutionMode do Auto Loader:\n"
        + "      addNewColumns  = adiciona colunas novas (padrao batch)\n"
        + "      rescue         = preserva registro com tipo incompativel em _rescued_data\n"
        + "      failOnNewColumns = falha quando aparece coluna nova\n"
        + "  * COPY INTO rastreado: rodar 2x NAO duplica (idempotente).\n"
        + "  * Destino SEMPRE em tabelas governadas por Unity Catalog.\n"
        + "  * Auto Loader precisa de checkpoint (checkpointLocation).\n"
    )


if __name__ == "__main__":
    main()

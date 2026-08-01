"""Lab: Unity Catalog — D7 Governance and Security.

Conceito: tabelas managed vs external, GRANT/REVOKE/DENY, column masking
e row filters. Domínio 'Governance and Security' (15%) na versao
04/05/2026 do exame. Script educacional (imprime o conceito).
"""


def main() -> None:
    print("=" * 74)
    print("  UNITY CATALOG — Governança e Segurança (DEA 2026, 15%)")
    print("=" * 74)

    print("\n  Hierarquia de objetos:  catalog . schema . table")
    print("  Exemplo: main.default.orders   (3 niveis)")

    print("\n" + "-" * 74)
    print("  MANAGED  x  EXTERNAL")
    print("-" * 74)
    rows = [
        ("Onde vivem os dados", "Storage gerenciado pelo UC", "Caminho/cloud storage que VOCE controla"),
        ("Quem gerencia o ciclo de vida", "Unity Catalog", "Voce (UC so registra metadata)"),
        ("DROP TABLE", "APAGA os arquivos de dados", "NAO apaga arquivos (so remove o registro)"),
        ("Uso tipico", "Tabelas de pipeline/ETL", "Dados compartilhados com outros sistemas"),
    ]
    for titulo, managed, external in rows:
        print(f"  {titulo:<30} | {managed:<28} | {external}")

    print("\n" + "-" * 74)
    print("  GRANT / REVOKE / DENY  (modelo ABAC — attribute-based)")
    print("-" * 74)
    codigo = """
    GRANT SELECT ON TABLE main.default.orders TO analysts;
    GRANT MODIFY ON SCHEMA main.default TO de_group;
    REVOKE SELECT ON TABLE main.default.orders FROM individual_user;
    DENY  MODIFY ON TABLE main.default.raw_bronze FROM app_sa;
    """
    print(codigo)
    print("  * Sempre aplicar o principio do MENOR PRIVILEGIO.")

    print("\n" + "-" * 74)
    print("  SEGURANCA FINA — nivel de linha / coluna")
    print("-" * 74)
    print(
        "  * COLUMN MASKING : funcao de mascaramento dinamico aplicada\n"
        "                      na consulta (ex.: CPF visivel so p/ quem pode).\n"
        "  * ROW FILTERS    : limita as LINHAS visiveis por usuario/claim\n"
        "                      (row-level security).\n"
        "  * LINEAGE        : rastreio de ponta a ponta da origem do dado.\n"
    )

    print("=" * 74)
    print("  Contexto UC (revisar, prioridade menor no guia de mai/2026):")
    print("=" * 74)
    print(
        "  - DELTA SHARING      : compartilha dados entre organizacoes sem copia\n"
        "                          (protocolo aberto e seguro).\n"
        "  - LAKEHOUSE FEDERATION : consulta federada a fontes externas\n"
        "                          (SQL Server, Postgres) sem mover dados.\n"
        "  O foco do exame 2026 e o CONTROLE DE ACESSO (managed x external,\n"
        "  GRANT/REVOKE/DENY, masking, row filters, ABAC).\n"
    )


if __name__ == "__main__":
    main()

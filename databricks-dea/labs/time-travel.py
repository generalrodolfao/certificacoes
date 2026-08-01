"""Lab: Time Travel no Delta Lake — D3 Transformation & Modeling.

Demonstra VERSION AS OF / TIMESTAMP AS OF, RESTORE e o cuidado com o
VACUUM (retention). Script educacional — imprime o conceito e os
comandos que caem na prova.
"""


def main() -> None:
    print("=" * 74)
    print("  DELTA LAKE — TIME TRAVEL (VERSION AS OF / RESTORE)")
    print("  Prova: D3 Transformation & Modeling (22%)")
    print("=" * 74)

    print(
        "\n  O Delta Lake registra TODA operacao no transaction log "
        "(_delta_log).\n"
        "  Cada transacao cria uma NOVA VERSÃO da tabela — por isso o\n"
        "  time travel funciona sem copias de backup."
    )

    print("\n" + "-" * 74)
    print("  1) DESCOBRIR VERSOES (historia da tabela)")
    print("-" * 74)
    print("""
    DESCRIBE HISTORY main.default.orders;
    -- mostra version, timestamp, operation (WRITE/MERGE/OPTIMIZE...)
    -- e operationMetrics de cada transacao""")

    print("\n" + "-" * 74)
    print("  2) LER VERSOES PASSADAS")
    print("-" * 74)
    print("""
    -- por numero de versao:
    SELECT * FROM main.default.orders VERSION AS OF 5;

    -- por data/hora:
    SELECT * FROM main.default.orders
    FOR TIMESTAMP AS OF '2026-05-04T00:00:00.000Z';""")

    print("\n" + "-" * 74)
    print("  3) RESTAURAR (voltar a tabela inteira a uma versao)")
    print("-" * 74)
    print("""
    RESTORE TABLE main.default.orders TO VERSION AS OF 5;
    -- ou por timestamp:
    RESTORE TABLE main.default.orders TO TIMESTAMP AS OF '2026-05-04T00:00:00.000Z';""")

    print("\n" + "-" * 74)
    print("  4) VACUUM — o grande perigo do time travel")
    print("-" * 74)
    print("""
    VACUUM main.default.orders RETAIN 100 HOURS;
    -- Apaga arquivos de versoes ANTERIORES ao periodo de retencao.
    -- ⚠️ Apos o VACUUM, essas versoes NAO podem mais ser lidas
    --    (o time travel alem do retention e destruido).""")

    print("=" * 74)
    print("  DICA DE PROVA")
    print("=" * 74)
    print(
        "  * 'recuperar o estado da tabela de N versoes atras'\n"
        "     -> RESTORE ... TO VERSION AS OF (ou TIMESTAMP AS OF).\n"
        "  * 'ler somente uma consulta historica sem alterar a tabela'\n"
        "     -> SELECT ... VERSION AS OF.\n"
        "  * 'query rapida em colunas de alta cardinalidade'\n"
        "     -> OPTIMIZE ... ZORDER BY (col)  |  Liquid Clustering (automatico).\n"
        "  * MERGE e o UPSERT padrao de CDC em Delta.\n"
    )


if __name__ == "__main__":
    main()

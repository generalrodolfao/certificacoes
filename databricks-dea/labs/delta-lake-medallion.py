"""Lab: Medallion (bronze → silver → gold) — D3 Transformation & Modeling.

Estrutura de notebook demonstrando o pipeline da arquitetura Medallion
com PySpark/SQL. Os trechos de codigo abaixo sao os MESMOS padroes que
caem na prova (leitura de codigo) — os blocos com aspas triplas sao
ilustrativos e devem ser executados dentro de um notebook Databricks.
Este script apenas imprime o conceito e o roteiro do pipeline.
"""


def mostrar_codigo(titulo: str, bloco: str) -> None:
    print(f"\n{'=' * 70}")
    print(f"  {titulo}")
    print("=" * 70)
    print(bloco)


def main() -> None:
    print("=" * 70)
    print("  MEDALLION ARCHITECTURE — bronze / silver / gold")
    print("  Prova: domínio 'Data Transformation and Modeling' (22%)")
    print("=" * 70)
    print(
        "\n  Bronze = dados BRUTOS como recebidos (fiel a origem, append-only).\n"
        "  Silver = dados LIMPOS, deduplicados e com tipos padronizados.\n"
        "  Gold   = dados AGREGADOS e prontos para consumo/BI."
    )

    # ---------- CAMADA 1: BRONZE ----------
    mostrar_codigo(
        "[1] BRONZE — ingestão bruta (Auto Loader / COPY INTO p/ tabela UC)",
        """# Arquivos brutos (JSON) chegando em cloud storage:
bronze = (
    spark.readStream
    .format("cloudFiles")
    .option("cloudFiles.format", "json")
    .option("cloudFiles.schemaLocation", "/tmp/schema/orders")
    .load("/tmp/landing/orders")
)
bronze.writeStream.option("checkpointLocation", "/tmp/cp/orders").start()

# Alternativa em lote idempotente (SQL):
#   COPY INTO main.default.orders_bronze
#   FROM '/tmp/landing/orders/' FILEFORMAT = JSON;""",
    )

    # ---------- CAMADA 2: SILVER ----------
    mostrar_codigo(
        "[2] SILVER — limpeza, deduplicação e padronização (PySpark)",
        """from pyspark.sql.functions import col

bronze = spark.table("main.default.orders_bronze")

silver = (
    bronze
    # Remove duplicatas com base na chave de negocio:
    .dropDuplicates(["order_id"])
    # Padroniza tipos (cast) e trata nulos:
    .withColumn("amount", col("amount").cast("decimal(10,2)"))
    .withColumn("customer_id", col("customer_id").cast("long"))
    .filter(col("customer_id").isNotNull())   # descarta registros sem cliente
    # Timestamp padronizado:
    .withColumn("event_ts", col("event_ts").cast("timestamp"))
)

silver.write.mode("append").saveAsTable("main.default.orders_silver")""",
    )

    # ---------- CAMADA 3: GOLD ----------
    mostrar_codigo(
        "[3] GOLD — agregações prontas para BI (PySpark/SQL)",
        """from pyspark.sql.functions import sum, count, avg

silver = spark.table("main.default.orders_silver")

gold = (
    silver
    .groupBy("customer_id", "order_date")
    .agg(
        count("order_id").alias("num_pedidos"),
        sum("amount").alias("valor_total"),
        avg("amount").alias("ticket_medio"),
    )
)
gold.write.mode("overwrite").saveAsTable("main.default.customers_daily_gold")

# Equivalente SQL:
#   CREATE OR REPLACE TABLE main.default.customers_daily_gold AS
#   SELECT customer_id, order_date,
#          COUNT(order_id) AS num_pedidos,
#          SUM(amount)    AS valor_total,
#          AVG(amount)    AS ticket_medio
#   FROM main.default.orders_silver
#   GROUP BY customer_id, order_date;""",
    )

    # ---------- GOLD com pipeline declarativo (ex-DLT) ----------
    mostrar_codigo(
        "[4] GOLD via Lakeflow Spark Declarative Pipelines (ex-DLT)",
        """-- MATERIALIZED VIEW = lote/full refresh (ideal p/ agregado gold):
CREATE OR REFRESH MATERIALIZED VIEW main.default.customers_daily_gold
AS
  SELECT customer_id, order_date,
         COUNT(order_id) AS num_pedidos,
         SUM(amount)     AS valor_total
  FROM main.default.orders_silver
  GROUP BY customer_id, order_date;""",
    )

    print(
        "\n" + "=" * 70
        + "\n  DICA DE PROVA\n"
        + "=" * 70
        + "\n  - Bronze = BRUTO | Silver = LIMPO | Gold = AGREGADO.\n"
        + "  - Deduplicacao no Spark: dropDuplicates(['coluna']) por chave.\n"
        + "  - MATERIALIZED VIEW = batch/full refresh | STREAMING TABLE = incremental.\n"
        + "  - Destino sempre governado por Unity Catalog (catalog.schema.table).\n"
    )


if __name__ == "__main__":
    main()

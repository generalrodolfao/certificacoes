# Databricks Certified Data Engineer Associate (DEA) — Laboratórios de Prática

Scripts **educacionais** (PySpark/SQL) para fixar os conceitos mais cobrados na versão **04/05/2026** do exame. Cada arquivo é autoexecutável em Python puro e **imprime** o conceito da prova com os trechos de código que você verá no exame — não requerem cluster Databricks para rodar.

| Lab | Domínio da prova | Conceito fixado |
|---|---|---|
| `delta-lake-medallion.py` | D3 — Transformation & Modeling | Arquitetura Medallion bronze→silver→gold (estrutura de notebook) |
| `auto-loader-vs-copy-into.py` | D2 — Ingestion & Loading | Quando usar Auto Loader vs COPY INTO vs Lakeflow Connect |
| `unity-catalog.py` | D7 — Governance & Security | Tabelas managed vs external, GRANT/REVOKE, ABAC |
| `dlt-quality.py` | D3 — Pipeline declarativo | Lakeflow Spark Declarative Pipelines (ex-DLT): expectativas de qualidade |
| `time-travel.py` | D3 — Delta Lake | Time travel (VERSION/TIMESTAMP AS OF), RESTORE e cuidado com VACUUM |

## Pré-requisitos

- Python 3.10+ (os scripts usam apenas a biblioteca padrão)
- **Recomendado:** conta no **Databricks Free Edition / Community Edition** para reproduzir os trechos reais:
  - https://community.cloud.databricks.com/

## Como usar

```bash
python labs/delta-lake-medallion.py
python labs/auto-loader-vs-copy-into.py
python labs/unity-catalog.py
python labs/dlt-quality.py
python labs/time-travel.py
```

## Como estudar

1. Rode o script e leia a saída — ela resume o **conceito da prova**.
2. Copie os trechos PySpark/SQL para um **notebook na Free Edition** e execute de verdade (crie tabelas de exemplo com `spark.range()`/`CREATE TABLE`).
3. Depois, feche o script e tente **reescrever o código de memória** — o exame cobra leitura de código, não decore, pratique.
4. Cruze com o `material-de-estudo.md` (seções correspondentes) e com o `quickref.md`.

> ⚠️ **Nomenclatura 2026:** o exame usa os nomes novos (Lakeflow Jobs, Lakeflow Spark Declarative Pipelines, Declarative Automation Bundles, Git Folders). Os scripts marcam sempre que um nome antigo ainda aparece na documentação.

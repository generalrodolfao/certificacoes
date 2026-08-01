# Guia de Estudo — Databricks Certified Data Engineer Associate (DEA)

> **Certificação:** Databricks Certified Data Engineer Associate (DEA)
> **Nível:** Associate (entrada para engenharia de dados no Databricks)
> **Versão do exame:** exam guide **04/05/2026** (versão atual; materiais anteriores a mai/2026 estão **desatualizados**)
> **Duração da prova:** 90 minutos
> **Número de questões:** 45 questões pontuadas de múltipla escolha (+ alguns itens não pontuados de teste/piloto, que não afetam a nota)
> **Nota de corte:** **não publicada** pela Databricks (estimativa da comunidade: ~70%)
> **Custo:** US$ 200 + impostos (sem cupom oficial de renovação)
> **Idiomas:** Inglês, Japonês, **Português (Brasil)**, Coreano
> **Entrega:** online proctored ou centro de testes (Kryterion / Webassessor)
> **Validade:** 2 anos (recertificar refazendo a versão vigente do exame)
> **Pré-requisito:** Nenhum formal. Recomendados ~6 meses de prática hands-on no Databricks.
> **Esforço estimado:** 60–100 h

---

## Índice

1. [Visão Geral e Domínios da Prova](#1-visão-geral-e-domínios-da-prova)
2. [D1 — Databricks Intelligence Platform (6%)](#2-d1--databricks-intelligence-platform-6)
3. [D2 — Data Ingestion and Loading (21%)](#3-d2--data-ingestion-and-loading-21)
4. [D3 — Data Transformation and Modeling (22%)](#4-d3--data-transformation-and-modeling-22)
5. [D4 — Working with Lakeflow Jobs (16%)](#5-d4--working-with-lakeflow-jobs-16)
6. [D5 — Implementing CI/CD (10%)](#6-d5--implementing-cicd-10)
7. [D6 — Troubleshooting, Monitoring and Optimization (10%)](#7-d6--troubleshooting-monitoring-and-optimization-10)
8. [D7 — Governance and Security (15%)](#8-d7--governance-and-security-15)
9. [Tabelas de Referência Rápida](#9-tabelas-de-referência-rápida)
10. [Cenários Práticos de Prova](#10-cenários-práticos-de-prova)
11. [Erros Comuns](#11-erros-comuns)
12. [Dicas de Prova](#12-dicas-de-prova)
13. [Recursos Oficiais de Estudo](#13-recursos-oficiais-de-estudo)

---

## 1. Visão Geral e Domínios da Prova

A versão de **04/05/2026** reorganizou o exame: passou de **5 para 7 domínios** e adotou a nomenclatura **Lakeflow**. Ingestão e Transformação continuam sendo o coração da prova (43% somados), mas ganharam força as seções de operação de pipelines (Lakeflow Jobs 16%, CI/CD 10%, Troubleshooting 10%). Governança caiu de ~35% para 15% — não negligencie, mas priorize os pesos.

| # | Domínio (nome oficial) | Peso | ~Questões (de 45) |
|---|---|---|---|
| 1 | **Databricks Intelligence Platform** | 6% | ~3 |
| 2 | **Data Ingestion and Loading** | 21% | ~9–10 |
| 3 | **Data Transformation and Modeling** | 22% | ~10 |
| 4 | **Working with Lakeflow Jobs** | 16% | ~7 |
| 5 | **Implementing CI/CD** | 10% | ~4–5 |
| 6 | **Troubleshooting, Monitoring and Optimization** | 10% | ~4–5 |
| 7 | **Governance and Security** | 15% | ~7 |

**Renomeações 2026 (Lakeflow) — decore, a prova usa os nomes novos:**

| Antes (2025) | Agora (2026) |
|---|---|
| Databricks Workflows / Jobs | **Lakeflow Jobs** |
| Delta Live Tables (DLT) | **Lakeflow Spark Declarative Pipelines** |
| Databricks Asset Bundles (DABs) | **Declarative Automation Bundles** (sigla DABs continua) |
| Databricks Repos | **Databricks Git Folders** |
| — | **Lakeflow Connect** (conectores gerenciados/standard de ingestão) |

**Regra de ouro para cenários:** leia o **requisito não funcional** do enunciado (latência, volume, frequência de chegada, custo, governança) — é ele que elimina as alternativas erradas. Desde mai/2026 o exame tem **questões de cenário** com código PySpark/SQL real.

> ⚠️ Código na prova: quando possível vem em **SQL**; nos demais casos, em **Python (PySpark)**. Treine leitura rápida da DataFrame API.

---

## 2. D1 — Databricks Intelligence Platform (6%)

### 2.1 Lakehouse e a arquitetura da plataforma

- **Lakehouse** = unificação de data lake (armazenamento barato e aberto em cloud object storage) com data warehouse (SQL, governança, performance). Uma única cópia de dados.
- **Componentes centrais:** armazenamento em **cloud object storage** (S3/ADLS/GCS) + **Delta Lake** (camada transacional) + **Unity Catalog** (governança) + computação (**Spark / Databricks SQL**) + **Lakeflow** (orquestração/CI).
- **Databricks Data Intelligence Platform** = plataforma sobre esse stack, com IA/GenAI embutida (ex.: AI Search, Model Serving).

### 2.2 Delta Lake (memorize — cai em TODAS as seções)

| Recurso | O que faz |
|---|---|
| **ACID** | Transações atômicas, consistentes, isoladas e duráveis sobre o object storage |
| **Time travel** | Acessar versões históricas: `VERSION AS OF` / `TIMESTAMP AS OF`; `RESTORE` volta a versão |
| **Schema enforcement** | Impede escrita com schema incompatível |
| **Schema evolution** | `mergeSchema` permite adicionar/alterar colunas |
| **MERGE / UPDATE / DELETE** | DML transacional (UPSERT de CDC) |
| **OPTIMIZE** | Bin-packing de arquivos pequenos + **ZORDER BY** (data skipping em colunas de alta cardinalidade) |
| **Liquid Clustering** | Substituição moderna do Z-Order (clustering incremental automático) |
| **Predictive optimization** | Otimização automática agendada pela plataforma |
| **VACUUM** | Apaga arquivos antigos além do `retention` (cuidado: **destrói time travel** além do período) |
| **Change Data Feed (CDF)** | Expõe mudanças (insert/update/delete) para downstream |
| **CHECK constraints / Generated columns** | Regras no nível da tabela |

O **transaction log** (`_delta_log`) registra cada operação — é o que garante ACID, time travel e capacidade de leitura concorrente.

### 2.3 Computação (compute) e modelo de custo

| Tipo de compute | Quando usar |
|---|---|
| **All-purpose cluster** | Notebooks interativos, exploração, desenvolvimento |
| **Job cluster** | Execução automática de jobs (inicia/finaliza por execução, mais barato) |
| **SQL Warehouse (Databricks SQL)** | Consultas SQL analíticas/BI, baixa latência, Photon |
| **Serverless vs Classic** | Serverless: startup rápido, paga por uso, sem gerenciar infra; Classic: clusters tradicionais que você controla |
| **Photon** | Motor vetorizado em C++ que acelera SQL — nem sempre ajuda (ex.: UDFs pesadas não se beneficiam) |

---

## 3. D2 — Data Ingestion and Loading (21%)

Objetivos: padrões de ingestão (batch, streaming, incremental), **Auto Loader**, **COPY INTO**, **Lakeflow Connect**, ingestão via JDBC/ODBC/REST, schema enforcement/evolution e **escolha do método certo**.

### 3.1 Padrões de ingestão

| Padrão | Descrição | Quando usar |
|---|---|---|
| **Batch** | Processa volumes em janelas fixas | Dados que chegam em lotes, SLAs de horas |
| **Streaming** | Processa continuamente (micro-batches / Structured Streaming) | Baixa latência, chegada contínua |
| **Incremental** | Processa apenas o que é novo | O padrão-ouro para reprocessamento barato |

### 3.2 Auto Loader

- Ingestão **incremental e contínua** de arquivos de cloud object storage (S3/ADLS/GCS).
- Detecta novos arquivos via **directory listing** (listagem do diretório) ou **file notification** (notificações do storage, ex.: SQS/EventBridge) — `cloudFiles` source.
- **Inferência e evolução de schema** automáticas (ideal para JSON).
- Requer um **checkpoint** (armazenado em `cloudFiles.schemaLocation`).
- Sintaxe típica:

```python
df = (spark.readStream
      .format("cloudFiles")
      .option("cloudFiles.format", "json")
      .option("cloudFiles.schemaLocation", "/path/schema")
      .load("/path/data")
      .writeStream
      .option("checkpointLocation", "/path/checkpoint")
      .start())
```

**Modos de evolução de schema (`schemaEvolutionMode`):**

| Modo | Comportamento |
|---|---|
| `addNewColumns` (padrão no batch) | Adiciona novas colunas sem falhar |
| `rescue` | Move registros com **tipo incompatível** para a coluna `_rescued_data` (o pipeline não quebra) |
| `failOnNewColumns` | Falha quando aparece coluna nova |
| `none` | Ignora colunas novas |

### 3.3 COPY INTO

- Comando **SQL** que carrega arquivos de cloud object storage para uma **tabela Delta governada por Unity Catalog**.
- **Idempotente e incremental:** a tabela registra os arquivos já processados — rodar o mesmo comando de novo **não duplica** dados.
- Perfeito para carregamentos em lote e "backfill"/one-time de volume grande.

```sql
COPY INTO main.default.orders
FROM '/mnt/landing/orders/'
FILEFORMAT = CSV
FORMAT_OPTIONS ('header' = 'true', 'inferSchema' = 'true')
COPY_OPTIONS ('mergeSchema' = 'true');
```

### 3.4 Lakeflow Connect

- Produto de ingestão gerenciada para **fontes empresariais**: conectores **managed** (Salesforce, SQL Server, Workday, ServiceNow, SharePoint…) e **standard**.
- Recomendado quando a fonte é um SaaS/banco corporativo — não é para arquivos em cloud storage (isso é Auto Loader/COPY INTO).
- Entrega dados em tabelas governadas por Unity Catalog.

### 3.5 Outros métodos

- **JDBC/ODBC ou REST** em notebooks para aterrissar dados em cloud storage ou direto em tabelas UC — normalmente orquestrados/agendados com Lakeflow Jobs.
- **Databricks Connect:** desenvolve/debuga código Spark localmente (IDE), conectando ao cluster remoto do workspace.

### 3.6 Escolhendo o método de ingestão (cai muito em cenário)

| Situação | Ferramenta |
|---|---|
| Novos arquivos chegam continuamente, schema evolui, baixa latência | **Auto Loader** |
| Carga em lote de volume grande, idempotente, via SQL | **COPY INTO** |
| Fonte SaaS/banco corporativo (Salesforce, SQL Server…) | **Lakeflow Connect** (managed) |
| Fonte customizada/externa | JDBC/ODBC/REST, partner connector |
| Semiestruturado/não estruturado (JSON aninhado) em arquivos | **Auto Loader** (inferência) |
| Necessidade de governança UC | Todos (destino sempre em tabelas UC) |

---

## 4. D3 — Data Transformation and Modeling (22%)

### 4.1 Medallion Architecture (bronze/silver/gold)

| Camada | Conteúdo | Característica |
|---|---|---|
| **Bronze** | Dados **brutos como recebidos** | Nenhuma limpeza; fiel à origem; append-only |
| **Silver** | Dados **limpos, deduplicados e padronizados** | Tipos corretos, nulos tratados, regras de qualidade aplicadas; suporta queries self-service |
| **Gold** | Dados **agregados e prontos para consumo/BI** | Agregações, KPIs, datasets otimizados; materialized views / streaming tables |

Fluxo típico: ler bronze com PySpark/SQL → limpar (nulos, tipos) → escrever silver → agregar → escrever gold.

```python
bronze = spark.table("main.default.orders_bronze")
silver = (bronze
          .dropDuplicates(["order_id"])
          .withColumn("amount", bronze["amount"].cast("decimal(10,2)"))
          .filter(col("customer_id").isNotNull()))
silver.write.mode("append").saveAsTable("main.default.orders_silver")
```

### 4.2 PySpark na prática (leitura de código cai SEMPRE)

- `select`, `withColumn`, `filter/where`, `groupBy` + `agg`, `join`, `selectExpr`, `dropDuplicates`
- **Deduplicação:** `df.dropDuplicates(["order_id"])` (por colunas) ou `drop_duplicates()` (linhas inteiras)
- **Joins:** escolher a estratégia certa — tabela de **dimensão pequena** → **broadcast join** (evita shuffle); tabelas grandes → sort-merge join. Dica: `spark.sql.autoBroadcastJoinThreshold` ou hint `/*+ BROADCAST(dim) */`
- **Agregações:** `groupBy(...).agg(sum, count, avg, ...)` ou SQL `GROUP BY`
- **Tuning básico (D3/D6):** `spark.sql.shuffle.partitions`, particionamento por coluna, broadcast hints.

### 4.3 DML no Delta Lake

- **MERGE** = UPSERT: insere, atualiza ou deleta conforme condição. **É o padrão para CDC** (Change Data Capture).

```sql
MERGE INTO main.default.orders AS t
USING updates AS u ON t.order_id = u.order_id
WHEN MATCHED THEN UPDATE SET t.status = u.status
WHEN NOT MATCHED THEN INSERT *;
```

- **APPLY CHANGES INTO** — processamento nativo de CDC dentro de pipelines declarativos (Lakeflow Spark Declarative Pipelines).

### 4.4 Lakeflow Spark Declarative Pipelines (ex-DLT)

- Pipelines declarativos: o **motor gerencia dependências, ordenação, checkpoints e qualidade** dos dados. Você declara tabelas/view, não a ordem de execução.
- Objetos principais:

| Objeto | Comportamento |
|---|---|
| **STREAMING TABLE** (`CREATE OR REFRESH STREAMING TABLE`) | Processamento **incremental** (streaming) |
| **MATERIALIZED VIEW** (`CREATE OR REFRESH MATERIALIZED VIEW`) | Computada em **lote/full refresh** (agregados gold) |
| **VIEW** | Passa transformações sem materializar |

- **Expectativas de qualidade (expectations):**

```sql
CREATE OR REFRESH STREAMING TABLE silver.orders
AS SELECT ... ;

-- dentro da definição:
CONSTRAINT valid_amount EXPECT (amount > 0) ON VIOLATION DROP ROW
```

| Ação ao violar | Comportamento |
|---|---|
| *(padrão — nenhuma cláusula)* | **Warn:** registra no event log e mantém a linha |
| `ON VIOLATION DROP ROW` | Remove a linha que violou |
| `ON VIOLATION FAIL UPDATE` | Falha o pipeline/update |

---

## 5. D4 — Working with Lakeflow Jobs (16%)

- **Lakeflow Jobs** (ex-Databricks Workflows) é o orquestrador de pipelines.

### 5.1 Tarefas e dependências

| Tópico | Detalhe |
|---|---|
| **Tipos de tarefa** | Notebook, SQL query, **pipeline task** (Lakeflow Spark Declarative Pipeline), dashboard, dbt… |
| **DAG task graph** | Gráfico de dependências: tarefa B só inicia após A concluir; falha/propagação configurável |
| **Parâmetros** | Passar parâmetros entre tarefas e para notebooks/SQL |

### 5.2 Control flow

- **Retries** (re-tentativas com backoff) e **políticas de falha**.
- **Tarefas condicionais:** *branching* (if/else sobre resultado de uma tarefa) e *looping* (executar bloco N vezes) — úteis quando o pipeline deve **pular etapas** se o dado não chegou.

### 5.3 Triggers (cai MUITO)

| Trigger | Tipo | Dispara quando |
|---|---|---|
| **Scheduled** | Time-based | Em horário recorrente definido (ex.: todo dia às 06:00) |
| **File arrival** | Data-driven | Um novo arquivo chega no local monitorado |
| **Table update** | Data-driven | Uma tabela/visualização é atualizada |

- **Time-based:** adequado quando há janela conhecida de processamento.
- **Data-driven (file arrival / table update):** adequado quando a disponibilidade dos dados é **irregular ou desconhecida** — evita rodar job vazio e processa assim que o dado chega.
- Regra de cenário: se o problema é *"o job roda às 06:00 mas os dados só chegam às 09:00"* → **data-driven** resolve; se há *"janela fixa de processamento de BI"* → **time-based**.

---

## 6. D5 — Implementing CI/CD (10%)

### 6.1 Databricks Git Folders (ex-Repos)

- Versiona **código de notebooks/SQL** integrado ao Git (GitHub, GitLab, Bitbucket, Azure DevOps).
- Branches, commits, pull requests e testes direto no workspace.
- Permite desenvolvedor/teste de código antes de promover a produção.

### 6.2 Declarative Automation Bundles (ex-Databricks Asset Bundles)

- Pacote declarativo (YAML) que **empacota, configura e promove** Lakeflow Jobs, Lakeflow Spark Declarative Pipelines e outros assets do workspace entre **dev / test / prod**.
- **Variáveis e overrides por ambiente** (`databricks.yml` com targets): um mesmo bundle, configurações diferentes por ambiente.
- Repetível, versionável e auditável — é a forma moderna de "infra como código" no Databricks.

### 6.3 Databricks CLI

- Automação de CI/CD: `databricks bundle validate`, `databricks bundle deploy`, `databricks bundle run`.
- Gerencia workspaces, jobs, clusters e bundles de forma scriptável.

---

## 7. D6 — Troubleshooting, Monitoring and Optimization (10%)

### 7.1 Monitoramento de jobs

| Recurso | Uso |
|---|---|
| **Lakeflow Jobs run history** | Compara tempos de execução atuais com **baselines históricos** — detecta lentidão/regressão |
| **Job UI / DAG view** | Status de cada tarefa, **bloqueios upstream** (qual tarefa travou o pipeline), tempos e taxas de falha |

### 7.2 Spark UI — sintomas e causas

| Sintoma no Spark UI | Causa provável |
|---|---|
| Estágio com poucas tarefas muito lentas / duração desigual | **Data skew** (partição com dados concentrados) |
| Alto volume de dados movidos entre executors | **Shuffle** excessivo |
| Dados gravados em disco durante o shuffle | **Disk spilling** (memória insuficiente) |
| Tarefas/executors com OutOfMemoryError | Skew + spill, particionamento inadequado |

- Diagnóstico começa nos **stage-level metrics do Spark UI** (não adivinhar).
- Mitigações: re-particionamento, broadcast join, aumentar paralelismo (`shuffle.partitions`), liquid clustering.

### 7.3 Otimização

- **Liquid Clustering** (sucessor do Z-Order): clustering incremental automático, sem operação manual `OPTIMIZE ... ZORDER BY`.
- **Predictive optimization:** otimizações agendadas automaticamente pela plataforma.
- **Diagnóstico de cluster:** falha de startup (config/limites), conflitos de bibliotecas (library conflicts), OOM.

---

## 8. D7 — Governance and Security (15%)

### 8.1 Unity Catalog — modelo de objetos

- Hierarquia de 3 níveis: **catalog → schema → table/view** (ex.: `main.default.orders`).
- Governa **dados, modelos, features e agentes** em um único lugar; **linhagem** (lineage) de ponta a ponta.
- Metastore por região; tabelas podem ser **managed** ou **external**.

| | Tabela **managed** | Tabela **external** |
|---|---|---|
| Onde vivem os dados | No storage gerenciado pelo UC | Em um caminho/cloud storage que você controla (ex.: `/mnt/...` ou S3 externo) |
| Quem gerencia o ciclo de vida | **Unity Catalog** | **Você** (o UC apenas registra o metadata) |
| `DROP TABLE` | **Apaga os arquivos de dados** | **Não apaga os arquivos** (só remove o registro) |
| Uso típico | Pipeline/ETL gerenciado | Dados compartilhados com outros sistemas |

### 8.2 Controle de acesso

- Modelo de privilégios **ABAC** (attribute-based access control).
- Comandos: `GRANT`, `REVOKE`, `DENY`.

```sql
GRANT SELECT ON TABLE main.default.orders TO analysts;
GRANT MODIFY ON SCHEMA main.default TO de_group;
REVOKE SELECT ON TABLE main.default.orders FROM individual_user;
```

- **Princípio do menor privilégio** em tudo.

### 8.3 Segurança fina (nível de linha/coluna)

| Recurso | O que faz |
|---|---|
| **Column masking** | Aplica **mascaramento dinâmico** em nível de coluna (função que roda na consulta; ex.: mascarar CPF para usuário sem permissão) |
| **Row filters** | **Filtra linhas** visíveis dinamicamente por usuário/claim (row-level security) |
| **Lineage** | Rastreia origem/transformações de cada dado |

### 8.4 Interoperabilidade (contexto UC)

- **Delta Sharing:** compartilhamento **seguro e aberto** de dados entre organizações (sem cópia; protocolo aberto).
- **Lakehouse Federation:** consulta **federada** a fontes externas (SQL Server, Postgres, etc.) sem mover/copiar os dados.
- No guia de mai/2026, o foco do domínio de governança é o **controle de acesso UC** (managed × external, GRANT/REVOKE/DENY, masking, row filters, ABAC) — revise Delta Sharing/Federation como contexto de UC, com prioridade menor.

---

## 9. Tabelas de Referência Rápida

### 9.1 Medallion

| Camada | Conteúdo | Exemplo de operação |
|---|---|---|
| Bronze | Bruto, fiel à origem | Ingestão (Auto Loader/COPY INTO), append |
| Silver | Limpo, deduplicado, padronizado | `dropDuplicates`, casts, filtros de nulos |
| Gold | Agregado, pronto p/ consumo | `groupBy + agg`, materialized views |

### 9.2 Auto Loader × COPY INTO

| Critério | Auto Loader | COPY INTO |
|---|---|---|
| Modelo | Incremental/contínuo (pode streaming) | Lote idempotente |
| Detecção de arquivos | Automática (listing ou notificação) | Manual (você dispara) |
| Schema | Inferência + evolução automáticas | `FORMAT_OPTIONS` / `mergeSchema` |
| Sintaxe | PySpark/SQL (`cloudFiles`) | SQL |
| Uso típico | Arquivos chegando continuamente | Carga grande/backfill, re-execução segura |
| Duplicação | Checkpoint evita reprocessar | Tracking interno de arquivos |

### 9.3 Triggers do Lakeflow Jobs

| Trigger | Categoria | Dispara |
|---|---|---|
| Scheduled | Time-based | Relógio (horário recorrente) |
| File arrival | Data-driven | Novo arquivo |
| Table update | Data-driven | Tabela atualizada |

### 9.4 Unity Catalog — managed × external

| | Managed | External |
|---|---|---|
| Storage | Gerenciado UC | Seu caminho |
| Ciclo de vida | UC | Você |
| DROP | Apaga dados | Mantém dados |

### 9.5 Delta Lake — comandos-chave

| Operação | Comando |
|---|---|
| Time travel (versão) | `SELECT ... FROM t VERSION AS OF 5` / `... FOR TIMESTAMP AS OF '2026-05-04'` |
| Restaurar versão | `RESTORE TABLE t TO VERSION AS OF 5` |
| Otimizar + z-ordering | `OPTIMIZE t ZORDER BY (col)` |
| Apagar arquivos velhos | `VACUUM t RETAIN 100 HOURS` (⚠️ destrói time travel além do retention) |
| UPSERT | `MERGE INTO ... USING ... WHEN MATCHED/NOT MATCHED` |
| Evolução de schema | `mergeSchema = true` |

---

## 10. Cenários Práticos de Prova

| Enunciado (palavra-chave) | Resposta esperada |
|---|---|
| Arquivos novos chegam continuamente em cloud storage, schema pode evoluir | **Auto Loader** (`cloudFiles`) |
| Carga em lote idempotente via SQL de S3/ADLS/GCS | **COPY INTO** |
| Fonte SaaS/corporativa (Salesforce, SQL Server, Workday) | **Lakeflow Connect** (managed connector) |
| Ingestão de JSON aninhado com evolução de schema | **Auto Loader** |
| Job rodar quando dados ficarem disponíveis (horário irregular) | Trigger **data-driven** (file arrival / table update) |
| Job rodar todo dia às 06:00 (janela fixa) | Trigger **scheduled** (time-based) |
| Pular etapas se a condição não for atendida | **Tarefa condicional** (branching/looping) |
| Atualizar tabela com mudanças (CDC) sem duplicar | **MERGE** |
| Dados brutos como recebidos | Camada **bronze** |
| Dados limpos e deduplicados | Camada **silver** |
| Agregados para BI | Camada **gold** (materialized view) |
| Recuperar estado da tabela de 3 versões atrás | **Time travel** (`VERSION AS OF` + `RESTORE`) |
| Promover job/pipeline entre dev → prod de forma declarativa | **Declarative Automation Bundles** |
| Versionar notebooks com branches/PRs | **Databricks Git Folders** |
| Automação de deploy em CI/CD | **Databricks CLI** (`bundle deploy`) |
| 1 tarefa demora muito mais que as outras num estágio | **Data skew** (Spark UI) |
| Comparar tempo de execução atual com histórico | **Run history** do Lakeflow Jobs |
| Tabela cujo DROP apaga os arquivos | Tabela **managed** |
| Tabela cujo DROP não apaga os arquivos | Tabela **external** |
| Mascarar CPF por usuário na consulta | **Column masking** |
| Restringir linhas visíveis por usuário | **Row filter** (row-level security) |

---

## 11. Erros Comuns

1. **Confundir Auto Loader com COPY INTO** — Auto Loader = contínuo/incremental, schema evolution; COPY INTO = lote idempotente via SQL.
2. **Achar que Lakeflow Connect é para arquivos em cloud storage** — é para fontes corporativas/SaaS (conectores managed/standard).
3. **Usar nomes antigos** — é **Lakeflow Jobs**, **Lakeflow Spark Declarative Pipelines** (não "DLT"), **Declarative Automation Bundles**, **Git Folders** (não "Repos").
4. **Trocar os objetos do pipeline declarativo** — STREAMING TABLE = incremental; MATERIALIZED VIEW = lote/full refresh.
5. **Confundir as camadas Medallion** — Bronze = bruto; Silver = limpo; Gold = agregado.
6. **Esquecer o comportamento das expectativas** — padrão é **warn** (não falha); DROP ROW remove; FAIL UPDATE quebra.
7. **Managed × external no DROP** — managed apaga os dados; external não.
8. **Achar que `VACUUM` é inofensivo** — apaga arquivos e destrói time travel além do retention.
9. **Nomenclatura Z-Order × Liquid Clustering** — Z-Order é operação manual (`OPTIMIZE ... ZORDER BY`); Liquid Clustering é incremental e automático.
10. **Governança como prioridade máxima** — na versão 2026 caiu para 15%; o núcleo é Ingestão (21%) + Transformação (22%) + Jobs (16%).

---

## 12. Dicas de Prova

1. **Use o exam guide de mai/2026** — material pré-2026 está defasado (5 domínios, nomes antigos).
2. **Leia a última frase** da questão primeiro: o que está sendo perguntado.
3. Identifique o **requisito não funcional** (latência, volume, frequência, governança, custo) e elimine quem resolve problema errado.
4. Código vem em **SQL primeiro, PySpark depois** — leia rápido `select/withColumn/filter/groupBy/agg/join/dropDuplicates`.
5. **Ritmo:** ~90 min para ~45 questões pontuadas → máximo **2 min por questão**; marque e volte.
6. Cuidado com **absolutos** (sempre/nunca/todos) nas alternativas.
7. Revise **run history, Spark UI (skew/shuffle/spill), triggers e ABAC** — são as novidades que reprovam.
8. Antes de agendar: **2+ simulados** deste kit (`index.html`) com **≥ 80%** e revisão dos erros.

---

## 13. Recursos Oficiais de Estudo

| Recurso | Link |
|---|---|
| Página do exame DEA | https://www.databricks.com/learn/certification/data-engineer-associate |
| **Exam Guide oficial (versão 04/05/2026)** | https://www.databricks.com/sites/default/files/2026-05/databricks-certified-data-engineer-associate-exam-guide-may-2026-000.pdf |
| **AI Prep Guide** (guia oficial de preparação 2026) | https://www.databricks.com/learn/training/certification (seção Getting Ready) |
| **Databricks Academy** | https://www.databricks.com/learn/training/login |
| **Databricks Free Edition / Community Edition** (hands-on grátis) | https://www.databricks.com/product/pricing · https://community.cloud.databricks.com/ |
| **Documentação** | https://docs.databricks.com/ |
| Curso oficial self-paced (Academy) | Data Ingestion with Lakeflow Connect · Deploy Workloads with Lakeflow Jobs · Build Data Pipelines with Lakeflow Spark Declarative Pipeline · Data Management and Governance with Unity Catalog · DevOps Essentials for Data Engineering |
| Curso instructor-led | Data Engineering with Databricks |
| **Simulado deste repo** | `index.html` (30 questões) |
| **Slides de revisão** | `estudo.html` |
| **Cola sheet de prova** | `quickref.md` |
| **Labs de prática** | `labs/` (medallion, auto loader × copy into, unity catalog, qualidade DLT, time travel) |
| Trilha do time | `../trilhas/trilha-databricks.md` |

> **Bons estudos!** A DEA é a certificação mais reconhecida da plataforma Databricks. O plano vencedor é simples: exam guide de mai/2026 + Databricks Academy + **muita prática hands-on na Free Edition** + simulados cronometrados. Foco em Ingestão (21%) + Transformação (22%) + Lakeflow Jobs (16%) = **59% da prova**.

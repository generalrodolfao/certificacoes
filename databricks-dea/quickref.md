# Databricks DEA — Quick Reference (Cola Sheet)

**Databricks Certified Data Engineer Associate (DEA)** — versão do exam guide **04/05/2026**
45 questões pontuadas (+ itens de teste não pontuados) · **90 min** · **US$ 200** · validade **2 anos**
Idioma **PT-BR disponível** · Nota de corte **não publicada** (~70% estimativa da comunidade) · Retake: 14 dias

> ⚠️ **Nomenclatura 2026 (Lakeflow):** Jobs→**Lakeflow Jobs** · DLT→**Lakeflow Spark Declarative Pipelines** · DABs→**Declarative Automation Bundles** · Repos→**Git Folders**.

---

## 1. Domínios e Pesos (cai na prova)

| # | Domínio | Peso | ~Questões |
|---|---|---|---|
| 1 | Databricks Intelligence Platform | 6% | ~3 |
| 2 | Data Ingestion and Loading | 21% | ~9–10 |
| 3 | Data Transformation and Modeling | 22% | ~10 |
| 4 | Working with Lakeflow Jobs | 16% | ~7 |
| 5 | Implementing CI/CD | 10% | ~4–5 |
| 6 | Troubleshooting, Monitoring and Optimization | 10% | ~4–5 |
| 7 | Governance and Security | 15% | ~7 |

Ingestão (21%) + Transformação (22%) + Jobs (16%) = **59%**. Código: SQL quando possível, senão PySpark.

> 💡 Regra de ouro: leia a **última frase** e o **requisito não funcional** (latência, volume, frequência, governança) — ele elimina os distratores.

---

## 2. Medallion

| Camada | Conteúdo |
|---|---|
| **Bronze** | Bruto como recebido (append-only) |
| **Silver** | Limpo, deduplicado, tipos padronizados |
| **Gold** | Agregado, pronto p/ BI (materialized views) |

---

## 3. Delta Lake (memorize)

- **ACID** + **transaction log** (`_delta_log`) no object storage
- **Time travel:** `VERSION AS OF` / `TIMESTAMP AS OF` · **RESTORE** volta versão
- **Schema enforcement** (bloqueia schema incompatível) · **evolution** (`mergeSchema`)
- **MERGE** = UPSERT (padrão p/ CDC) · **APPLY CHANGES INTO** p/ CDC declarativo
- **OPTIMIZE** (bin-packing) + **ZORDER BY (col)** · **Liquid Clustering** = sucessor automático/incremental
- **VACUUM RETAIN** — ⚠️ apaga arquivos e **destrói time travel** além do retention
- **CDF** (change data feed) expõe mudanças p/ downstream

---

## 4. Auto Loader × COPY INTO

| | **Auto Loader** | **COPY INTO** |
|---|---|---|
| Modelo | Incremental/**contínuo** | **Lote idempotente** |
| Detecção | Automática (listing / file notification) | Manual (você dispara) |
| Schema | Inferência + evolução automáticas | `mergeSchema`/`FORMAT_OPTIONS` |
| Sintaxe | `cloudFiles` (PySpark/SQL) | SQL |
| Uso | Arquivos chegando sempre | Carga grande / backfill |

`schemaEvolutionMode`: `addNewColumns` (padrão batch) · `rescue` (registros com tipo incompatível → `_rescued_data`) · `failOnNewColumns` · `none`.

**Lakeflow Connect** = fonte corporativa/SaaS (Salesforce, SQL Server, Workday) — **não** é para arquivos em cloud storage.

---

## 5. Lakeflow Spark Declarative Pipelines (ex-DLT)

| Objeto | Comportamento |
|---|---|
| **STREAMING TABLE** | Incremental (streaming) |
| **MATERIALIZED VIEW** | Lote / full refresh (gold) |
| **VIEW** | Sem materializar |

**Expectativas:** `CONSTRAINT ... EXPECT (cond) ON VIOLATION …`
- *(nenhuma cláusula)* = **WARN** (mantém linha, registra) — padrão
- `DROP ROW` = remove a linha
- `FAIL UPDATE` = quebra o pipeline

---

## 6. Lakeflow Jobs — Triggers

| Trigger | Tipo | Dispara |
|---|---|---|
| **Scheduled** | time-based | Relógio (ex.: 06:00) |
| **File arrival** | data-driven | Novo arquivo |
| **Table update** | data-driven | Tabela atualizada |

- Tarefas: notebook, SQL, **pipeline task**, dashboard → **DAG de dependências**.
- **Control flow:** retries + tarefas condicionais (branching/looping) para pular etapas.
- Cenário: *"dados chegam em horário irregular"* → **data-driven**; *"janela fixa de BI"* → **time-based**.

---

## 7. CI/CD

| Ferramenta | Função |
|---|---|
| **Git Folders** (ex-Repos) | Versionar notebooks + branches/PRs |
| **Declarative Automation Bundles** (ex-DABs) | Empacotar/promover jobs+pipelines dev→test→prod; variáveis por `target` |
| **Databricks CLI** | `databricks bundle validate/deploy/run` em CI automatizado |

---

## 8. Troubleshooting / Otimização

| Sintoma | Causa |
|---|---|
| Tarefas muito desiguais num estágio | **Data skew** |
| Muito dado movido entre executors | **Shuffle** excessivo |
| Dado gravado em disco no shuffle | **Disk spilling** |
| OutOfMemoryError | Skew/spill/particionamento |

- Diagnóstico: **stage metrics no Spark UI** (não adivinhar).
- **Run history** (Lakeflow Jobs) compara execução atual × baseline histórico; **DAG view** acha bloqueio upstream.
- **Liquid Clustering** + **predictive optimization** = otimização moderna (sem `ZORDER BY` manual).

---

## 9. Governança (Unity Catalog)

Hierarquia: **catalog.schema.table** (`main.default.orders`)

| | **Managed** | **External** |
|---|---|---|
| Dados | Storage gerenciado UC | Seu caminho |
| Ciclo de vida | UC | Você |
| `DROP TABLE` | **Apaga os arquivos** | **Não apaga** |

- **GRANT / REVOKE / DENY** (ABAC): `GRANT SELECT ON TABLE … TO analysts;`
- **Column masking** = mascaramento dinâmico por coluna (ex.: CPF)
- **Row filters** = linha visível por usuário (row-level security)
- **Lineage** de ponta a ponta · **Delta Sharing** (compartilhamento entre orgs) · **Lakehouse Federation** (query federada) = contexto UC
- Menor privilégio sempre.

---

## 10. Erros Comuns

1. Auto Loader × COPY INTO (contínuo × lote)
2. Lakeflow Connect é p/ SaaS/banco, **não** p/ arquivos
3. Nomes antigos: "Workflows", "DLT", "Asset Bundles", "Repos" ✗
4. STREAMING TABLE (incremental) × MATERIALIZED VIEW (lote)
5. Bronze=bruto · Silver=limpo · Gold=agregado
6. Expectativa padrão = **warn**, não falha
7. Managed DROP apaga dados; external não
8. `VACUUM` destrói time travel além do retention
9. Z-Order (manual) × Liquid Clustering (automático/incremental)
10. Superestimar governança — agora são 15%

---

## 11. Palavra-chave → Resposta

| Cenário | Resposta |
|---|---|
| Arquivos novos contínuos, schema evolui | **Auto Loader** |
| Carga em lote idempotente (SQL) | **COPY INTO** |
| Fonte SaaS/corporativa | **Lakeflow Connect** |
| JSON aninhado / semiestruturado | **Auto Loader** |
| Job quando dado chegar | **Data-driven trigger** |
| Job em horário fixo | **Scheduled trigger** |
| Pular etapa condicionalmente | **Tarefa condicional** |
| UPSERT de CDC | **MERGE** |
| Dado bruto / limpo / agregado | **Bronze / Silver / Gold** |
| Voltar tabela 3 versões | **RESTORE ... VERSION AS OF** |
| Promover pipeline dev→prod | **Declarative Automation Bundle** |
| Versionar notebooks | **Git Folders** |
| Deploy em CI | **Databricks CLI** |
| 1 tarefa muito mais lenta | **Data skew** |
| Comparar execução × histórico | **Run history** |
| Mascarar coluna por usuário | **Column masking** |
| Filtrar linha por usuário | **Row filter** |

---

## 12. Recursos Rápidos

| Recurso | Link |
|---|---|
| Página do exame | https://www.databricks.com/learn/certification/data-engineer-associate |
| Exam Guide 04/05/2026 | https://www.databricks.com/sites/default/files/2026-05/databricks-certified-data-engineer-associate-exam-guide-may-2026-000.pdf |
| Databricks Academy | https://www.databricks.com/learn/training/login |
| Free Edition / Community | https://community.cloud.databricks.com/ |
| Docs | https://docs.databricks.com/ |
| Simulado deste repo | `index.html` (30 questões) |
| Slides de revisão | `estudo.html` |

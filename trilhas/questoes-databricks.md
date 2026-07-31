# Banco de Questões — Trilha Databricks de Certificações (Dados & IA)

> **Atualizado em 2026.** Questões de múltipla escolha (4 alternativas) cobrindo LHF, DEA (versão mai/2026), MLA, GAIA e CEA, com nível de dificuldade misto (fácil/médio/difícil) e cenários práticos de dados/IA. Fatos alinhados ao catálogo Databricks vigente em julho/2026.

---

## Questão 1 — Lakehouse: conceito central (fácil)

**Pergunta:** Qual é a principal diferença entre uma arquitetura lakehouse (Databricks) e a arquitetura clássica que separa data lake e data warehouse?

- A) No lakehouse, dados transacionais ficam em banco relacional e dados analíticos em objetos binários
- B) No lakehouse, dados estruturados e não estruturados ficam armazenados juntos em um formato aberto sobre o armazenamento de objetos, combinando flexibilidade de data lake com desempenho e garantias de warehouse
- C) O lakehouse exige duas cópias dos dados: uma para análise e outra para ML
- D) No lakehouse, todos os dados precisam ser carregados em memória antes da consulta

**Resposta:** B — O lakehouse unifica o armazenamento de objetos (como o S3) com um formato transacional aberto (Delta Lake), permitindo ACID, governança e SQL/BI sem duplicar dados entre lake e warehouse. A e C descrevem o modelo antigo; D é falso.

---

## Questão 2 — Delta Lake: time travel (médio)

**Pergunta:** Uma pipeline escreveu por engano dados incorretos na tabela Delta `silver.transacoes`. O time precisa recuperar a versão da tabela de ontem para auditoria e reprocessamento. Qual recurso do Delta Lake permite consultar uma versão histórica?

- A) Delta Sharing
- B) Time travel, usando `SELECT * FROM silver.transacoes VERSION AS OF <versão>` ou `TIMESTAMP AS OF <data>`
- C) `OPTIMIZE` com `ZORDER BY`
- D) `MERGE` com `WHEN NOT MATCHED`

**Resposta:** B — O Delta Lake mantém o histórico de versões (snapshots) e o time travel permite ler uma versão/instante passado via `VERSION AS OF` ou `TIMESTAMP AS OF`. Delta Sharing (A) é para compartilhar dados, OPTIMIZE/ZORDER (C) é para performance e MERGE (D) é para upsert.

---

## Questão 3 — Medallion architecture (médio)

**Pergunta:** Em uma arquitetura Medallion no Databricks, um time ingere logs brutos de aplicação e depois aplica limpeza (tipos, nulos, deduplicação) e, por fim, agregações para BI. Qual mapeamento de camadas está correto?

- A) Bronze = dados validados para BI; Silver = dados brutos; Gold = limpeza
- B) Bronze = dados brutos como ingeridos; Silver = dados limpos, deduplicados e padronizados; Gold = agregações prontas para consumo
- C) Bronze = agregações; Silver = dados brutos; Gold = dados limpos
- D) As três camadas são idênticas; o nome é apenas decorativo

**Resposta:** B — O padrão Medallion é: **bronze** (raw, como ingerido), **silver** (dados válidos, limpos e deduplicados) e **gold** (tabelas agregadas otimizadas para BI/analytics). A ordem é o que elimina as demais alternativas.

---

## Questão 4 — Auto Loader / ingestão (médio)

**Pergunta:** Uma equipe precisa ingerir arquivos CSV que chegam continuamente em um diretório de objetos, processando apenas os arquivos **novos** de forma incremental. Qual abordagem nativa do Databricks atende melhor?

- A) Ler manualmente todos os arquivos a cada execução, sem controle de estado
- B) Auto Loader com `cloudFiles` no path de origem, que rastreia arquivos processados e detecta chegadas automaticamente
- C) Carregar os arquivos em um notebook e rodar em loop com `time.sleep`
- D) Usar apenas `spark.read.csv` em cada execução, sem reescrita

**Resposta:** B — O Auto Loader (fonte `cloudFiles`) monitora o diretório e processa **somente arquivos novos** de forma incremental, mantendo estado. Ler tudo a cada execução (A/D) reprocessa dados e não escala; loop em notebook (C) não é processamento incremental gerenciado.

---

## Questão 5 — Unity Catalog: governança centralizada (médio)

**Pergunta:** Uma empresa quer aplicar políticas de acesso a dados e modelos em todo o Databricks — para equipes de engenharia, análise e ML — em um único ponto de governança. Qual componente do Databricks cumpre esse papel?

- A) Apache Spark UI
- B) Unity Catalog, que centraliza catálogo, permissões e linhagem de dados, modelos e outros ativos em um metastore
- C) Delta Live Tables com expectativas
- D) Lakeflow Jobs com retries

**Resposta:** B — O Unity Catalog é a camada de governança central do Databricks: gerencia permissões, catalogação e linhagem de tabelas, volumes, modelos e até agentes/GenAI em um único metastore. Spark UI (A) é interface de jobs, DLT (C) é qualidade de dados e Jobs (D) é orquestração.

---

## Questão 6 — Unity Catalog: managed vs external (difícil)

**Pergunta:** Um time cria a tabela `catalog.default.vendas` com `USING DELTA LOCATION 's3://bucket/vendas'` e depois a `CREATE TABLE catalog.default.clientes` sem especificar `LOCATION`. Qual afirmação sobre as duas tabelas é correta?

- A) Ambas são managed tables gerenciadas pelo Unity Catalog
- B) `vendas` é uma **external table** (dados apontam para um storage externo) e `clientes` é uma **managed table** (dados gerenciados sob o armazenamento do metastore); a external exige permissão de acesso ao storage
- C) `vendas` é managed e `clientes` é external
- D) Nenhuma das duas é catalogada no Unity Catalog

**Resposta:** B — Com `LOCATION` explícito cria-se uma **external table** (os dados ficam no caminho indicado e precisam de acesso do metastore ao storage); sem `LOCATION` cria-se uma **managed table**, cujos arquivos são gerenciados sob o storage do metastore (drop remove os dados). Distinguir as duas é cobrado na DEA (Governança).

---

## Questão 7 — Spark/Notebooks: lazy evaluation (médio)

**Pergunta:** Ao executar em um notebook Databricks o código abaixo, quantas ações são disparadas?

```python
df = spark.read.parquet("dbfs:/dados/vendas")
df2 = df.select("cliente", "valor").filter("valor > 100")
df2.count()
df2.show()
```

- A) Nenhuma; o código apenas cria DataFrames
- B) Uma; apenas o `count()` é executado
- C) Duas; `count()` e `show()` são ações que disparam o processamento lazy
- D) Três; `read`, `select` e `filter` são ações

**Resposta:** C — No Spark, as transformações (`select`, `filter`, `read`) são **lazy** — só montam o plano. As **ações** (`count()` e `show()`) é que disparam a execução. Como há duas ações, há dois disparos (recomputando ou reutilizando cache conforme o caso).

---

## Questão 8 — Spark: otimização de joins (difícil)

**Pergunta:** Um job faz o join de uma tabela grande de vendas com uma dimensão pequena de produtos (~2.000 linhas) centenas de vezes por execução. Qual estratégia reduz o shuffle e acelera o job?

- A) Fazer cartesian join para evitar lookup
- B) Broadcast join, com `broadcast()` (ou `spark.sql.autoBroadcastJoinThreshold`), copiando a dimensão pequena para cada executor e eliminando o shuffle
- C) Repartition de 200.000 partições em toda a tabela
- D) Serializar a dimensão em um único driver node

**Resposta:** B — Quando uma das tabelas é pequena o suficiente, o **broadcast join** a envia para os executores, eliminando o shuffle de sort-merge/hash join. Cartesian (A) explode o resultado, repartição excessiva (C) degrada performance e (D) não é como o Spark resolve joins.

---

## Questão 9 — Delta Live Tables (DLT): qualidade de dados (médio)

**Pergunta:** Em uma pipeline Delta Live Tables, um time quer que a pipeline **pare e avise** quando a proporção de registros inválidos em uma tabela ultrapassar um limite. Qual recurso do DLT atende esse requisito?

- A) `OPTIMIZE` agendado
- B) Expectativas com `@expect` / `@expect_or_drop`, e política de tratamento configurada para a pipeline
- C) Unity Catalog row filters
- D) Delta Sharing com recipients

**Resposta:** B — As **expectativas do DLT** definem regras de qualidade (constraints) por tabela; conforme a política configurada, podem **parar a pipeline** (`expect`), rejeitar registros (`expect_or_fail`) ou simplesmente descartar (drop). OPTIMIZE (A) é performance, row filters (C) são segurança e Sharing (D) é troca de dados.

---

## Questão 10 — MLflow: ciclo de vida de ML (médio)

**Pergunta:** Um time treina vários experimentos de um modelo e precisa comparar métricas, versionar o melhor run e promovê-lo para produção com curadoria. Qual combinação de recursos do MLflow é a mais adequada?

- A) MLflow Tracking para registrar parâmetros/métricas + MLflow Model Registry para registrar, versionar e promover o modelo (Staging/Production)
- B) Somente notebooks, salvando o modelo como arquivo local
- C) AutoML para produzir o deploy sem registro
- D) Delta Sharing para compartilhar o modelo

**Resposta:** A — O **MLflow Tracking** captura runs (params, métricas, artefatos) e o **Model Registry** versiona modelos e gerencia transições de stage (Staging → Production), com curadoria. Notebooks locais (B) não versionam nem promovem; AutoML (C) treina mas o registro/promoção ainda é via MLflow; Sharing (D) não é para lifecycle de modelo.

---

## Questão 11 — Model Serving (médio)

**Pergunta:** Um modelo aprovado no MLflow Model Registry precisa ficar disponível como endpoint para aplicações consumirem previsões via API, com escalabilidade automática e sem o time gerenciar infraestrutura. Qual serviço do Databricks atende?

- A) Databricks Model Serving, que serve modelos registrados do Model Registry em endpoints gerenciados (com autoscaling e SLAs)
- B) Um cluster interativo aberto 24/7
- C) Lakeflow Jobs com cron
- D) Databricks SQL endpoints para executar Python

**Resposta:** A — O **Model Serving** do Databricks publica modelos do Model Registry como endpoints de inferência gerenciados, com autoscaling e monitoramento. Cluster interativo (B) não é produção, Jobs (C) é orquestração de workloads e SQL endpoints (D) são para consultas, não para servir modelos.

---

## Questão 12 — GenAI: RAG com dados da empresa (médio)

**Pergunta:** Uma empresa quer um assistente que responda perguntas com base em manuais técnicos armazenados no lakehouse, citando fontes e **sem retreinar** um foundation model. Qual abordagem no Databricks é a mais recomendada?

- A) Fine-tuning do foundation model com os manuais
- B) RAG: indexar os documentos com embeddings no Databricks (ex.: AI Search/vector search), recuperar os trechos relevantes na consulta e injetá-los no prompt
- C) Rodar o foundation model localmente em um cluster para cada chamada
- D) Usar apenas o prompt sem nenhuma informação externa

**Resposta:** B — A abordagem RAG recupera trechos relevantes (via busca vetorial/semântica, ex. AI Search) e os insere no prompt, dando respostas fundamentadas em fontes, com custo menor e sem retreinar. Fine-tuning (A) não é necessário para busca documental; (C) e (D) não agregam o contexto do documento.

---

## Questão 13 — GenAI/Agentes: governança e ferramentas (difícil)

**Pergunta:** Ao construir um agente de IA no Databricks que acessa dados sensíveis do lakehouse, um time precisa garantir que o agente só use dados/tabelas que o usuário tem permissão de ver, e que o modelo e as ferramentas sejam catalogados de forma auditável. Qual conjunto de recursos suporta isso?

- A) Unity Catalog aplicando permissões a tabelas, modelos e ferramentas do agente + linhagem/auditoria centralizada
- B) Somente senha na página do notebook
- C) Desativar o controle de acesso para simplificar a operação
- D) Usar apenas o prompt para instruir o agente a não acessar dados sensíveis

**Resposta:** A — O **Unity Catalog estende a governança a ativos de IA** (modelos, agentes, ferramentas) e aplica as mesmas permissões de dados ao contexto do agente, com linhagem e auditoria. Instrução no prompt (D) não é um controle de segurança real; senha em notebook (B) e desativar controle (C) são inseguras.

---

## Questão 14 — Catálogo e validade 2026 (fácil)

**Pergunta:** Em 2026, um profissional recém-certificado na Databricks Certified Data Engineer Associate quer planejar a manutenção da credencial e conhecer as novidades do catálogo. Qual afirmação está correta?

- A) A certificação vale 5 anos e é renovada automaticamente por um exame de nível superior
- B) A certificação vale **2 anos** e a recertificação exige refazer a versão **atual** do exame; o Hadoop Migration Architect foi aposentado em 2024, e a Databricks lançou as certificações **Generative AI Engineer Associate** (2025) e **Context Engineer Associate** (2026)
- C) A DEA vale 2 anos, mas passar no DEP renova a DEA automaticamente sem refazer prova
- D) A DEA foi substituída pela Context Engineer Associate em 2026

**Resposta:** B — Certificações Databricks valem **2 anos** e a única via de recertificação é refazer a versão vigente do exame (sem renovação aninhada — descarta C). O Hadoop Migration Architect saiu de linha em **01/08/2024** (retirado), e as novidades do portfólio são GAIA (2025) e CEA (2026). A DEA continua ativa e foi **atualizada** em mai/2026, não substituída (descarta D).

---

*Fonte: databricks.com/learn/training/certification e páginas oficiais dos exames (DEA versão mai/2026, MLA, GAIA), FAQ de certificação. Verifique sempre o exam guide vigente antes de agendar.*

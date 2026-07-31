# Trilha Databricks de Certificações — Dados e Inteligência Artificial

> **Atualizado em 2026.** Catálogo Databricks verificado no site oficial (databricks.com/learn/training/certification) e nas páginas dos exames. Nomes e status refletem o portfólio vigente em julho/2026, incluindo o reposicionamento da Databricks para IA generativa (GenAI Engineer, Context Engineer, AI Search, agentes) sobre o Lakehouse.

---

## Índice

1. Visão geral do ecossistema Databricks de certificações
2. Trilha Databricks focada em IA e dados (ênfase) — fases e sequência recomendada
3. Detalhamento por certificação
4. Recursos oficiais de preparação
5. Plano de renovação (2 anos)
6. Dicas específicas de prova
7. Benchmarks e Comparações

---

## 1. Visão geral do ecossistema Databricks de certificações

A Databricks organiza suas credenciais em **dois níveis** (nomenclatura própria, diferente da AWS):

| Nível | Objetivo | Pré-requisito | Preço |
|---|---|---|---|
| **Accreditation / Badge** | Alfabetização no Lakehouse / fundamentos de IA | Nenhum | **Gratuito** |
| **Certification** | Validação de competência prática por função | Nenhum (experiência hands-on recomendada) | **US$ 200** |

**Nota sobre códigos:** ao contrário da AWS (CLF-C01, DEA-C01), a Databricks **não publica códigos alfanuméricos oficiais** para os exames. As siglas usadas neste documento (DEA, DEP, MLA, MLP, GAIA, CEA) são convenções de mercado — não são códigos oficiais.

### Catálogo completo 2026

**Accreditations (badges, gratuitos):**
- ✅ **Databricks Accredited Lakehouse Platform Fundamentals** (badge "Databricks Fundamentals") — portão de entrada do Lakehouse; sem prova proctored, assessment gratuito na Databricks Academy.
- ✅ **Generative AI Fundamentals** — badge gratuito (LLMs, prompt engineering, GenAI no Databricks).
- ✅ **AI Agent Fundamentals** — badge gratuito (novo 2025/26; design de agentes, tool use, sistemas autônomos).
- ✅ **Analytics Fundamentals** — accreditation nova em 2026 (analytics moderno no Databricks, SQL + BI).
- ✅ **AWS / Azure / GCP Platform Architect** — badges de arquitetura de Databricks em cada nuvem (gratuitos para clientes/parceiros).
- ✅ **Platform Administrator** — accreditation de administração (Unity Catalog, clusters, usuários/roles). **Não existe "Platform Administrator Associate"**: o nível oficial é accreditation (badge), não certificação proctored.

**Certifications (proctored, US$ 200, validade 2 anos):**

| Certificação | Nível | Questões | Tempo |
|---|---|---|---|
| Data Analyst Associate | Associate | 45 | 90 min |
| **Data Engineer Associate** | Associate | 45 | 90 min |
| **Data Engineer Professional** | Professional | 59 | 120 min |
| **Machine Learning Associate** | Associate | 48 | 90 min |
| **Machine Learning Professional** | Professional | 59 | 120 min |
| **Generative AI Engineer Associate** | Associate | 45 | 90 min |
| **Context Engineer Associate** | Associate | 45 | 90 min |
| Apache Spark Developer Associate | Associate | 45 | 90 min |

**Movimentações recentes do portfólio (importante):**

- ❌ **Databricks Certified Hadoop Migration Architect** — aposentada em **01/08/2024** (não é mais possível agendar).
- 🆕 **Generative AI Engineer Associate** — lançada em **2025**; é a certificação de IA generativa da trilha (RAG, Model Serving, AI Search, Unity Catalog).
- 🆕 **Context Engineer Associate** — **nova em 2026**; cobre design, montagem e governança de contexto para sistemas de IA agênticos no Databricks. É o próximo passo natural de quem faz GAIA.
- 🆕 **AI Agent Fundamentals** (badge) e **Analytics Fundamentals** (accreditation) — novos em 2025/2026.
- ⚠️ **Data Engineer Associate atualizado em 04/05/2026**: novo exam guide com ênfase em **Lakeflow** (Jobs, Connect, Spark Declarative Pipelines), Delta Live Tables, Unity Catalog, Delta Sharing, Lakehouse Federation, Declarative Automation Bundles (ex- Databricks Asset Bundles) e questões de cenário. Materiais anteriores a mai/2026 estão **desatualizados**.
- ℹ️ **Rebranding 2026:** a Databricks unificou produtos sob a marca **Lakeflow** (ex.: Databricks Workflows/Jobs → *Lakeflow Jobs*, Databricks Asset Bundles → *Declarative Automation Bundles*). As provas refletem a nomenclatura nova.

---

## 2. Trilha Databricks focada em IA e dados (ênfase) — fases e sequência recomendada

A Databricks não tem um exame "Foundational pago" como a AWS: a base é a **accreditation gratuita** e as certificações começam no nível Associate. A trilha é **enxuta e curta** comparada à AWS — o que a torna atraente quando tempo é o recurso mais escasso.

### Fase 1 — Fundamentos (gratuito)

**Databricks Accredited Lakehouse Platform Fundamentals** — badge

| Certificação | Código* | Esforço (h) | Custo | Dificuldade (1–5) | Pré-requisito |
|---|---|---|---|---|---|
| Lakehouse Platform Fundamentals | LHF | 8–15 h | Gratuito | 1 | Nenhum |

- Objetivo na trilha: Lakehouse, Delta Lake, Unity Catalog, Databricks SQL, Databricks ML e GenAI — como os componentes se encaixam.
- Aproveite para acumular também os badges gratuitos **Generative AI Fundamentals** e **AI Agent Fundamentals** (4 vídeos curtos cada): eles adiantam a Fase 2 de IA.

### Fase 2 — Nível Associate (módulo central)

| Certificação | Código* | Esforço (h) | Custo | Dificuldade (1–5) | Pré-requisito |
|---|---|---|---|---|---|
| Data Engineer Associate | DEA | 60–100 h | US$ 200 | 3 | Nenhum (hands-on recomendado) |
| Machine Learning Associate | MLA | 70–110 h | US$ 200 | 3 | Nenhum (6+ meses hands-on recomendado) |
| Generative AI Engineer Associate | GAIA | 70–110 h | US$ 200 | 4 | Nenhum (6+ meses hands-on recomendado) |

**Data Engineer Associate (DEA)** — 45 questões, 90 min, US$ 200, disponível em **PT-BR**. Domínios (exam guide mai/2026): Databricks Intelligence Platform 6% · Data Ingestion and Loading 21% · Data Transformation and Modeling 22% · Working with Lakeflow Jobs 16% · Implementing CI/CD 10% · Troubleshooting, Monitoring and Optimization 10% · Governance and Security 15%. Foco: ETL com PySpark/SQL, Medallion (bronze/silver/gold), Auto Loader, Delta Lake, Delta Live Tables, orquestração com Lakeflow Jobs e governança com Unity Catalog.

**Machine Learning Associate (MLA)** — 48 questões, 90 min, US$ 200, PT-BR. Domínios: Databricks Machine Learning 38% · ML Workflows 19% · Model Development 31% · Model Deployment 12%. Foco: AutoML, experimentos, tuning, seleção, MLflow e deploy em Model Serving — **não** cobre GenAI.

**Generative AI Engineer Associate (GAIA)** — 45 questões, 90 min, US$ 200, PT-BR. Domínios: Design Applications 14% · Data Preparation 14% · Application Development 30% · Assembling and Deploying Apps 22% · Governance 8% · Evaluation and Monitoring 12%. Foco: **RAG**, LLM chains, AI Search (busca semântica/embeddings), Model Serving, MLflow para lifecycle e Unity Catalog para governança. É a certificação de IA generativa da trilha.

### Fase 3 — Nível Professional

| Certificação | Código* | Esforço (h) | Custo | Dificuldade (1–5) | Pré-requisito |
|---|---|---|---|---|---|
| Data Engineer Professional | DEP | 120–180 h | US$ 200 | 5 | DEA + 2 anos de prática (recomendado) |
| Machine Learning Professional | MLP | 130–190 h | US$ 200 | 5 | MLA + 2 anos de prática (recomendado) |

**Data Engineer Professional (DEP)** — 59 questões, 120 min, US$ 200. Domínio avançado de arquitetura de dados em produção: desenho de pipelines complexos (batch + streaming), tuning de Spark, Delta Lake em larga escala, performance, observabilidade e padrões de ingestão.

**Machine Learning Professional (MLP)** — 59 questões, 120 min, US$ 200. ML em produção de ponta a ponta: arquitetura de pipelines de ML, MLOps, governança de modelos e escalabilidade com Databricks ML.

### Sequência recomendada para um perfil que quer IA **e** dados

```
LHF (badge gratuito)
   │
   ├── DEA (Data Engineer Associate) ────► DEP (Data Engineer Professional)
   │           │
   │           └──► GAIA (GenAI Engineer Associate) ──► CEA (Context Engineer Associate)
   │
   └── MLA (ML Associate) ───────────────► MLP (ML Professional)
```

Para um perfil de carreira em **IA + dados**:

1. **LHF** (grátis) → valida a base conceitual do Lakehouse em horas.
2. **DEA** primeiro: é a certificação mais reconhecida e o alicerce da plataforma. Sem dados bem governados no Lakehouse não há RAG nem ML confiável — e a DEA entrega Delta Lake, Unity Catalog e pipelines.
3. **GAIA** em seguida: converte a base de dados em entregável de IA (RAG sobre dados da empresa com AI Search + Model Serving + governança). É a certificação mais alinhada à demanda 2026 de IA generativa/agentes.
4. **CEA** (novo 2026) como aprofundamento em sistemas agênticos — apenas se o trabalho for em agentes.
5. **DEP** ou **MLP** como teto: DEP se o seu trilho for engenharia/arquitetura de dados; MLP se o trilho for modelos clássicos/MLOps em produção.
6. **MLA** só se necessário: para quem atua com ML tradicional (AutoML, MLflow, deploy) e ainda não tem a GAIA — na maioria dos perfis de IA moderna, GAIA > MLA.

**Por que essa ordem?** A Databricks é, na essência, uma plataforma de **dados primeiro** (Delta Lake + Unity Catalog). O modelo de mercado em 2026 recompensa quem domina o caminho *dado → contexto → modelo → agente*. A DEA entrega o "dado", a GAIA o "modelo/agente". A MLA fica opcional e sobreposta.

### Como a certificação Databricks se integra a um portfólio AWS/Azure

A Databricks **roda nas três nuvens** — AWS, Azure e GCP — e é multi-cloud por construção. Por isso:

- **Databricks + AWS:** complementa a trilha AWS (CLF → DEA-C01 → MLA/AIP). O diferencial é que a DEA da Databricks é **agnóstica de nuvem** e testa Spark/Delta de verdade; a DEA-C01 da AWS testa serviços gerenciados (Glue, Redshift, EMR). Juntas, cobrem o mesmo dado duas vezes: "plataforma Databricks" + "nuvem AWS". O badge **AWS Platform Architect** (gratuito) fecha a ponte para quem configura Databricks na AWS.
- **Databricks + Azure:** é a combinação com maior adoção no mundo corporativo (Azure Databricks) — comum em empresas Microsoft enterprise e órgãos públicos. O badge **Azure Platform Architect** valida deployment/segurança na Azure.
- **Databricks + GCP:** crescente para cargas data-heavy/ML; badge **GCP Platform Architect** análogo.
- **Estratégia realista de portfólio:** 1 certificação de nuvem (ex.: AWS DEA-C01 ou Azure DP-203) **+** 1 certificação de plataforma (Databricks DEA) cobre "onde o dado vive" + "como o dado é processado". Não é redundância — é a dupla mais pedida em vagas de engenharia de dados moderna.

---

## 3. Detalhamento por certificação

| Certificação | Código* | Nível | Duração / Questões | Preço | Pré-requisitos | Esforço estimado |
|---|---|---|---|---|---|---|
| Lakehouse Platform Fundamentals | LHF | Badge | On-demand + assessment | Gratuito | Nenhum | 8–15 h |
| Generative AI Fundamentals | GAF | Badge | On-demand | Gratuito | Nenhum | 2–4 h |
| AI Agent Fundamentals | AAF | Badge | On-demand | Gratuito | Nenhum | 2–4 h |
| Analytics Fundamentals | ANF | Badge | On-demand + assessment | Gratuito | Nenhum | 5–10 h |
| Platform Administrator | PADM | Badge | On-demand + assessment | Gratuito (clientes) | Nenhum | 10–20 h |
| AWS/Azure/GCP Platform Architect | ARCH | Badge | On-demand + assessment | Gratuito (clientes) | Nenhum | 10–20 h |
| Data Analyst Associate | DAA | Associate | 45 q / 90 min | US$ 200 | Nenhum | 40–60 h |
| Data Engineer Associate | DEA | Associate | 45 q / 90 min | US$ 200 | Nenhum | 60–100 h |
| Machine Learning Associate | MLA | Associate | 48 q / 90 min | US$ 200 | Nenhum | 70–110 h |
| Generative AI Engineer Associate | GAIA | Associate | 45 q / 90 min | US$ 200 | Nenhum | 70–110 h |
| Context Engineer Associate | CEA | Associate | 45 q / 90 min | US$ 200 | Nenhum | 50–80 h |
| Apache Spark Developer Associate | SDAP | Associate | 45 q / 90 min | US$ 200 | Nenhum | 60–100 h |
| Data Engineer Professional | DEP | Professional | 59 q / 120 min | US$ 200 | DEA + prática | 120–180 h |
| Machine Learning Professional | MLP | Professional | 59 q / 120 min | US$ 200 | MLA + prática | 130–190 h |

\* Siglas de convenção de mercado; a Databricks não publica códigos oficiais de exame.

---

## 4. Recursos oficiais de preparação

- **Databricks Academy** — plataforma de treinamento oficial (`databricks.com/learn/training/login`). Os badges gratuitos (LHF, GenAI, AI Agent, Analytics) são feitos aqui.
- **Exam Guides** — o documento oficial por exame, com domínios e pesos (sempre em `databricks.com/sites/default/files/<ano>/...`). **Use a versão vigente**: o DEA mudou em 04/05/2026; material de terceiros pré-2026 está defasado.
- **AI Prep Guide** — guia oficial de preparação que a Databricks passou a publicar em 2026 para **todas** as certificações.
- **Databricks Free Edition / Community Edition** — workspace gratuito para prática hands-on (Spark, notebooks, Delta Lake). É **essencial**: as provas exigem leitura de código PySpark/SQL real.
- **Databricks Documentation** — Delta Lake, Unity Catalog, MLflow, Model Serving, AI Search, Lakeflow.
- **Webinars de revisão (community)** — sessões oficiais da comunidade Databricks para cada exame.
- **Simulados de terceiros:** há menos material de preparação que para AWS/Azure/GCP. Use os simulados da comunidade (ex.: *r/databricks* e parceiros de treinamento) apenas como reforço — **nunca como fonte primária**, pois a Databricks muda o exam guide com frequência.

---

## 5. Plano de renovação (2 anos)

Todas as certificações Databricks **expirarem em 2 anos**. Estratégias:

- ✅ **Recertificar refazendo a versão atual do exame** — essa é a única via oficial de renovação (não há renovação por cursos como o mecanismo novo da AWS).
- ❌ **Não há renovação aninhada**: passar num Professional **não** renova automaticamente os Associates anteriores (diferente da AWS). Cada exame é independente.
- ❌ **Não há cupom oficial padrão de 50%** de desconto na recertificação: o custo por ciclo é US$ 200 inteiros.
- ✅ **Databricks oferece acesso gratuito à prática** (Free Edition) para reduzir o custo de *preparação* da recertificação — o custo fixo é só a prova.

**Checklist de renovação:**
- [ ] Anotar a data de validade no portal `credentials.databricks.com`
- [ ] Como a validade é curta (2 anos), **escolha no máximo 2 certificações para manter simultaneamente** — evitar ciclo infinito de recertificação
- [ ] Na recertificação, baixar o exam guide **atual** (não o do ciclo anterior): a plataforma muda rápido (ex.: Lakeflow, 2026)
- [ ] Repetir o ciclo de preparação com prática hands-on na Free Edition antes de reagendar

---

## 6. Dicas específicas de prova

**Gerais:**
- Leia o **Exam Guide oficial** — o escopo é exato e muda por versão; o que não está lá não cai.
- As provas são **curtas** (45–48 questões em 90 min no Associate) e de múltipla escolha única. Reserve 20–25 min para revisão.
- Código vem em **Python (PySpark) ou SQL** — pratique leitura rápida de DataFrame API. Toda a parte de ML é Python.
- Questões de cenário (desde mai/2026 no DEA): leia o requisito não-funcional (latência, custo, governança) — é ele que elimina alternativas.

**LHF:** memorizar o encaixe dos componentes (Delta Lake no armazenamento, Unity Catalog na governança, Databricks SQL no analítico, ML/GenAI na camada de IA) — prova conceitual, sem execução de tarefa.

**DEA:** domine **Medallion (bronze/silver/gold)**, **Auto Loader** e **COPY INTO** para ingestão, **Delta Live Tables** (expectativas de qualidade), **Lakeflow Jobs** (triggers time-based vs data-driven), **Delta Lake** (time travel, MERGE, z-ordering) e **Unity Catalog** (tabelas managed vs external). Governança vale 15% — não negligencie.

**MLA:** foco em **MLflow** (tracking, Model Registry, Model Serving), **AutoML**, feature engineering e métricas de avaliação/seleção. É a prova mais "clássica" da trilha — GenAI não cai aqui.

**GAIA:** o caminho é **dado → embeddings → RAG → deploy**. Estude AI Search (indexação vetorial, chunking), Model Serving (serving endpoints, foundations models + custom), MLflow para lifecycle, **avaliação de RAG** (retrieval quality, faithfulness, latência) e governança (Unity Catalog para modelos/agentes). Guardar o peso dos domínios: Application Development vale 30%.

**DEP/MLP:** prática vale mais que teoria — monte pipelines e modelos reais na Free Edition. Estude tuning de Spark (shuffle, broadcast, particionamento), padrões de ingestão (batch vs streaming, checkpoint), observabilidade de jobs e arquitetura MLOps de ponta a ponta.

**Custos totais da trilha núcleo (IA + dados):** LHF $0 + DEA $200 + GAIA $200 = **US$ 400**. Com opcionais (MLA/DEP/MLP): US$ 200 por exame adicional. Não há cupom de renovação — **orçamente US$ 200 por ciclo de 2 anos por certificação mantida**.

---

## Benchmarks e Comparações

### 1. Benchmark interno da trilha Databricks

| Certificação | Código | Esforço (h) | Custo | Dificuldade (1–5) | Tempo típico de preparo |
|---|---|---|---|---|---|
| Lakehouse Platform Fundamentals | LHF | 8–15 h | Gratuito | 1 | 1–2 semanas |
| Generative AI Fundamentals | GAF | 2–4 h | Gratuito | 1 | 1–2 dias |
| AI Agent Fundamentals | AAF | 2–4 h | Gratuito | 1 | 1–2 dias |
| Data Analyst Associate | DAA | 40–60 h | US$ 200 | 2 | 1–2 meses |
| Data Engineer Associate | DEA | 60–100 h | US$ 200 | 3 | 2–3 meses |
| Machine Learning Associate | MLA | 70–110 h | US$ 200 | 3 | 2–3 meses |
| Generative AI Engineer Associate | GAIA | 70–110 h | US$ 200 | 4 | 3 meses |
| Context Engineer Associate | CEA | 50–80 h | US$ 200 | 4 | 2–3 meses |
| Apache Spark Developer Associate | SDAP | 60–100 h | US$ 200 | 4 | 2–3 meses |
| Data Engineer Professional | DEP | 120–180 h | US$ 200 | 5 | 4–6 meses |
| Machine Learning Professional | MLP | 130–190 h | US$ 200 | 5 | 4–6 meses |

### 2. Comparação entre plataformas para IA e dados

| Métrica | AWS | Azure | GCP | Databricks |
|---|---|---|---|---|
| 1ª credencial de IA | AIF-C01 (50-70h) | AI-901 (20-30h) | Generative AI Leader (10-20h) | LHF + GenAI Fundamentals (gratuito, 10-20h) |
| Custo trilha IA completa | ~US$ 400-650 | ~US$ 363-528 | ~US$ 398-523 | **~US$ 200-400** |
| Esforço trilha IA completa | ~410-530h | ~175-255h | ~105-165h | **~150-250h** |
| Dificuldade das provas | Média-alta | Média | Alta (Professional) | Média (provas curtas 45-59 questões) |
| Reconhecimento de mercado | Muito alto | Alto (enterprise/Microsoft) | Alto (data/ML) | Alto no nicho lakehouse/dados&IA; menor que hyperscalers |
| Renovação | 3 anos (aninhada) | Fundamentals vitalícia; Associate 1 ano | 3 anos (renewal exam) | **2 anos** (refazer a versão atual; sem renovação aninhada) |
| Salário médio EUA (2026) | Alto | Alto | Topo (~US$ 170-220k) | Alto em empresas data-heavy |
| Melhor para | Startups, cloud-native, mercado amplo | Enterprise, Microsoft 365, órgãos públicos | Empresas data-heavy, ML profundo | Empresas com Lakehouse/Unity Catalog, engenharia de dados e GenAI sobre dados proprietários |

### 3. Benchmark de mercado IA 2026 (ordem de demanda)

IA generativa/agentes > engenharia de dados > ML/MLOps > analytics

**Posicionamento da Databricks:** **forte em engenharia de dados** (Delta Lake, Lakeflow, Medallion — a DEA é a certificação mais reconhecida da plataforma) e **forte em IA aplicada ao dado proprietário** (GAIA/CEA: RAG, AI Search, agentes governados por Unity Catalog). É **mais fraca** em analytics puro (DAA existe, mas o BI é commodity) e **neutra a forte** em ML clássico (MLA/MLP sólidas, porém menos demandadas que GenAI). No contexto 2026, quem domina "dados + GenAI sobre o lakehouse" tem a combinação de maior valor da plataforma.

### 4. Quando escolher Databricks vs nuvem genérica (matriz de perfil → recomendação)

| Perfil | Recomendação |
|---|---|
| Engenheiro de dados trabalhando com Spark/Delta/lakehouse | **Databricks (DEA → DEP)** — é a certificação que valida a ferramenta que a vaga pede |
| Empresa já usa Databricks (Unity Catalog, DLT) | **Databricks primeiro**, depois a nuvem hospedeira (AWS/Azure/GCP Platform Architect) |
| Cientista/engenheiro de ML clássico em produção | Databricks **MLP** forte se a empresa usa a plataforma; senão AWS MLA/Azure/GCP |
| IA generativa/agentes sobre dados proprietários | Databricks **GAIA + CEA** — RAG + governança de contexto é o diferencial do lakehouse |
| Entrando no mercado, busca reconhecimento amplo de currículo | **AWS primeiro** (CLF/AIF) — hyperscaler tem alcance maior; Databricks depois como diferenciação |
| Startup cloud-native sem Databricks | AWS ou GCP — não vale introduzir Databricks só pela certificação |
| Enterprise Microsoft (AD, 365, órgão público) | **Azure + Databricks** — a combinação Azure Databricks é a mais adotada no segmento |
| Recurso mais escasso é tempo/custo | Databricks: trilha núcleo **~150-250h e US$ 200-400** — mais curta e barata que AWS |

### 5. Ponto de vista Databricks

- **Onde vence:** dados unificados — o lakehouse elimina o silo entre data lake e warehouse (uma cópia de dados, não duas); **Delta Lake** entrega ACID, time travel e schema evolution em produção; **Unity Catalog** governa dados, modelos, features e agentes em um único lugar (vantagem real sobre cloudwarehouses fragmentados); **Databricks SQL** (Photon) de alta performance; **GenAI sobre o lakehouse** (AI Search/RAG + Model Serving + agentes) com a governança de dados já embutida; trilha curta e barata (US$ 200/exame, badges gratuitos); exames disponíveis em **PT-BR** e atualizados para a nomenclatura 2026 (Lakeflow).
- **Onde perde:** reconhecimento menor que os hyperscalers — não é uma "certificação de nuvem", e recrutadores/empresas sem Databricks não a valorizam; provas menos padronizadas e com **menos material de estudo de terceiros** (poucos simulados, guias que mudam a cada 1-2 anos); mercado/salário **mais nichado** — a demanda é concentrada em empresas com plataforma Databricks; renovação a cada **2 anos** com custo cheio e **sem** renovação aninhada nem cupom oficial (mais cara de manter ao longo do tempo do que parece no ticket de US$ 200).

---

*Fonte: databricks.com/learn/training/certification (catálogo oficial), páginas oficiais dos exames DEA/MLA/GAIA, exam guide do DEA (versão mai/2026) e FAQ de certificação. Verifique sempre o exam guide vigente antes de agendar — a Databricks atualiza os exames com frequência e a nomenclatura mudou em 2026 (Lakeflow).*

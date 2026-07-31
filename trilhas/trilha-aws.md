# Trilha AWS de Certificações — Dados e Inteligência Artificial

> **Atualizado em 2026.** Portfólio AWS verificado no site oficial (aws.amazon.com/certification). Os nomes, códigos e status refletem o catálogo vigente em julho/2026, incluindo o reposicionamento da AWS para IA generativa (Bedrock, agentes e MLOps).

---

## 1. Visão geral do ecossistema AWS de certificações

A AWS organiza suas certificações em **quatro níveis**:

| Nível | Objetivo | Experiência recomendada | Preço |
|---|---|---|---|
| **Foundational** | Alfabetização em nuvem / IA. Sem pré-requisito | Até 6 meses | US$ 100 |
| **Associate** | Validação de competência técnica por função (role-based) | 1–2 anos | US$ 150 |
| **Professional** | Domínio avançado de arquitetura e soluções em produção | 2+ anos | US$ 300 |
| **Specialty** | Especialização em tecnologia ou domínio específico | 2–5 anos | US$ 300 |

**Movimentações recentes do portfólio (importante):**

- ✅ **Ativas hoje:** Cloud Practitioner (CLF-C02), AI Practitioner (AIF-C01), Machine Learning Engineer Associate (MLA-C01 → **MLA-C02**), Data Engineer Associate (DEA-C01), Generative AI Developer Professional (**AIP-C01** — nova, registro aberto).
- ⏳ **Em transição:** Machine Learning Engineer Associate — o exame está sendo atualizado; o **MLA-C02** abre inscrições em **01/09/2026** e o **MLA-C01** sai de linha em inglês em **28/09/2026** (beta: ME1-C02).
- ❌ **Descontinuadas:** **Data Analytics Specialty (DAS-C01)** — aposentada em mar/2025 (substituída pela DEA-C01); **Machine Learning Specialty (MLS-C01)** — aposentada em **31/03/2026** (substituída pela MLA-C01). Quem já as possui mantém a credencial ativa por 3 anos.

---

## 2. Trilha AWS focada em IA (ênfase) — o caminho principal

A AWS reposicionou o portfólio para a era da IA generativa: a antiga trilha "ML Specialty" foi substituída por uma progressão mais enxuta e orientada a funções (**ML Engineer Associate** e o novo **Generative AI Developer Professional**).

### Fase 1 — Fundamentos de nuvem
**AWS Certified Cloud Practitioner (CLF-C02)** — Foundational

- Pré-requisito: nenhum. Perfil: qualquer pessoa (inclusive gestão/vendas).
- Esforço: **40–60 h** | 90 min, 65 questões, US$ 100 | Disponível em **PT-BR**.
- Domínios (pesos): Cloud Concepts 24% · Security & Compliance 34% · Cloud Technology & Services 34% · Billing, Pricing & Support 12%.
- Objetivo na trilha: base de serviços, billing, well-architected e segurança (IAM, S3, EC2).

### Fase 2 — Fundamentos de IA
**AWS Certified AI Practitioner (AIF-C01)** — Foundational

- Pré-requisito: CLF-C02 recomendado (mas não obrigatório).
- Esforço: **50–70 h** | 90 min, 65 questões, US$ 100 | Disponível em **PT-BR**.
- Domínios (pesos): Fundamentos de IA/ML 24% · Fundamentos de GenAI 28% · Aplicações de Foundation Models 34% · IA Responsável 14%.
- Objetivo na trilha: LLMs, Foundation Models, **Amazon Bedrock**, SageMaker, prompt engineering, RAG e responsáveis boas práticas.

### Fase 3 — Nível Associate (módulo central da trilha de IA)
**AWS Certified Machine Learning Engineer – Associate (MLA-C01 → MLA-C02)** — Associate

- Pré-requisito: **1 ano de experiência** com SageMaker/ML engineering (recomendado) + AIF-C01.
- Esforço: **120–150 h** | 130 min, 65 questões, US$ 150 | EN/JA/KO/ZH.
- Domínios (pesos, guia oficial MLA-C01): Data Preparation & Feature Engineering 20% · Model Development 22% · Deployment & Orchestration 24% · Monitoring, Maintenance & Security 20% · Automation & Optimization 14%.
- **Atenção 2026:** planeje fazer **MLA-C02** (abre em set/2026) ou conclua o MLA-C01 antes de 28/09/2026.
- Objetivo na trilha: colocar ML em produção — pipelines, SageMaker (train/tune/transform), endpoints, CI/CD para ML (MLOps), monitoramento e custo.

### Fase 4 — Evolução para Professional/Specialty
Após o Associate, dois caminhos de aprofundamento:

1. **AWS Certified Generative AI Developer – Professional (AIP-C01)** — Professional, 180 min, 75 questões, **US$ 300** (novo, registro aberto em 2026). Requer 2+ anos em cloud + 1 ano em GenAI. Foco: produção de soluções com **Bedrock** (RAG, agentes, guardrails, avaliação, segurança e custo). É a certificação de topo da trilha de IA.
2. **AWS Certified Solutions Architect – Associate (SAA-C03)** — opcional, mas o melhor "ponte" para arquitetura de soluções de dados/IA e pré-requisito tradicional de muitas vagas.

### Resumo da trilha de IA

| Fase | Certificação | Código | Nível | Status 2026 | Esforço |
|---|---|---|---|---|---|
| 1 | Cloud Practitioner | CLF-C02 | Foundational | ✅ Ativa | 40–60 h |
| 2 | AI Practitioner | AIF-C01 | Foundational | ✅ Ativa | 50–70 h |
| 3 | Machine Learning Engineer | MLA-C01 / **MLA-C02** | Associate | ⏳ Transição p/ C02 | 120–150 h |
| 4 | Generative AI Developer | **AIP-C01** | Professional | ✅ Nova / aberta | 200–250 h |
| 4 (alt.) | Solutions Architect | SAA-C03 | Associate | ✅ Ativa | 120–160 h |

---

## 3. Trilha AWS focada em dados (braço alternativo)

Para quem prefere o lado da engenharia de dados, com evolução natural para IA:

| Fase | Certificação | Código | Nível | Status 2026 | Esforço |
|---|---|---|---|---|---|
| 1 | Cloud Practitioner | CLF-C02 | Foundational | ✅ Ativa | 40–60 h |
| 2 | Data Engineer Associate | **DEA-C01** | Associate | ✅ Ativa | 120–150 h |
| 3 | Data Analytics Specialty | **DAS-C01** | Specialty | ❌ **Aposentada (mar/2025)** | — |
| 3 (alt.) | Machine Learning Engineer | MLA-C01/C02 | Associate | ✅ Ativa | 120–150 h |
| 3 (alt.) | Security Specialty | SCS-C02 | Specialty | ✅ Atualizada | 160–200 h |
| 4 | Generative AI Developer | AIP-C01 | Professional | ✅ Nova | 200–250 h |

**AWS Certified Data Engineer – Associate (DEA-C01)** — Associate, 130 min, 65 questões, US$ 150.
Perfil: 2–3 anos em engenharia de dados + 1–2 anos com serviços AWS.

- Domínios (pesos): Data Ingestion & Transformation 34% · Data Store Management 26% · Data Operations & Support 22% · Data Security & Governance 18%.
- Foco: S3, Glue, Redshift, Athena, Kinesis, DynamoDB, Lambda, Step Functions, EMR, Lake Formation, IAM/KMS.
- **Obs.:** a DAS-C01 (Specialty) foi descontinuada em mar/2025 — a **DEA-C01 é a sucessora oficial** e o caminho atual para carreira em dados. A AWS recomenda como próximo passo a **Security Specialty (SCS-C02)** para quem atua com governança de dados.

---

## 4. Detalhamento por certificação

| Certificação | Código | Nível | Duração / Questões | Preço | Pré-requisitos | Esforço estimado |
|---|---|---|---|---|---|---|
| Cloud Practitioner | CLF-C02 | Foundational | 90 min / 65 | US$ 100 | Nenhum | 40–60 h |
| AI Practitioner | AIF-C01 | Foundational | 90 min / 65 | US$ 100 | CLF (recomendado) | 50–70 h |
| Machine Learning Engineer | MLA-C01→C02 | Associate | 130 min / 65 | US$ 150 | AIF + 1 ano ML Eng | 120–150 h |
| Data Engineer | DEA-C01 | Associate | 130 min / 65 | US$ 150 | CLF + 1–2 anos AWS | 120–150 h |
| Generative AI Developer | AIP-C01 | Professional | 180 min / 75 | US$ 300 | AIF/MLA/DEA + 2 anos | 200–250 h |
| Solutions Architect (ponte) | SAA-C03 | Associate | 130 min / 65 | US$ 150 | CLF + 1 ano | 120–160 h |
| Security Specialty (dados) | SCS-C02 | Specialty | 170 min / 65 | US$ 300 | Associate + 2 anos | 160–200 h |

**Recursos oficiais por exame (padrão AWS):**

- **AWS Skill Builder** — plano de preparação oficial em 4 etapas (`skillbuilder.aws/category/exam-prep/<exame>`): Practice Question Set → cursos digitais → revisão com flashcards → **Official Practice Exam**.
- **Ramp-Up Guides** — roteiro de estudos gratuito por área: *Cloud Practitioner*, *Machine Learning & AI* e *Data Analytics* (dica: `aws.amazon.com/training/ramp-up-guides`).
- **Exam Readiness / Exam Prep Plans** — trilha oficial no Skill Builder com simulado oficial (US$ 29 no Skill Builder ou incluso no plano pago).
- **AWS Cloud Quest / Builder Labs / SimuLearn** — prática hands-on no console.
- **Simulados (fora da AWS):** Tutorials Dojo, Whizlabs e a comunidade *r/AWSCertifications* (Review Exams). Use simulados apenas como reforço, nunca como fonte primária.

---

## 5. Ponto de junção entre os braços (dados ↔ IA)

O elo entre engenharia de dados e IA na AWS é a **DEA-C01 e a MLA-C01**, que se complementam:

```
CLF-C02 (fundamentos)
   │
   ├── AIF-C01 ──► MLA-C01/C02 ──► AIP-C01 (GenAI Developer Pro)
   │                    │
   └──► DEA-C01 ────────┘
            │
            └──► SCS-C02 (segurança de dados) / SAA-C03 (arquitetura)
```

- **Engenheiro de dados** prepara o "caminho do dado" (ingestão, armazenamento, qualidade) → **ML Engineer** transforma isso em modelos em produção → **GenAI Developer** constrói aplicações de IA generativa sobre Bedrock.
- Quem fizer **DEA-C01 + MLA-C01** cobre o ciclo completo de "dados para IA em produção" — combinação de alto valor no mercado.
- **AIF-C01 é automaticamente renovada** ao passar na **MLA-C01** (recertificação aninhada).

---

## 6. Serviços-chave que caem na prova

| Serviço | Papel na trilha de dados/IA | Onde cai |
|---|---|---|
| **S3** | Armazenamento de dados brutos, data lake, treino (SageMaker) e versionamento de datasets | CLF, AIF, MLA, DEA |
| **EC2** | Cálculo para processamento, EMR e inferência tradicional | CLF, DEA, SAA |
| **Lambda** | Serverless para pipelines, triggers de eventos e orquestração leve | CLF, MLA, DEA |
| **SageMaker** | Ciclo de vida de ML: notebooks, treino (train), tuning, deploy, endpoints e monitoring | AIF, MLA, AIP |
| **Bedrock** | Foundation Models, RAG (Knowledge Bases), agentes, guardrails e avaliação — **o serviço central da trilha de IA** | AIF, AIP |
| **Redshift** | Data warehouse analítico (OLAP), ingestão de data lake e queries em larga escala | DEA |
| **DynamoDB** | Banco NoSQL de alta performance p/ dados de aplicação e servem de contexto a modelos | CLF, DEA, SAA |
| **IAM** | Identidade, políticas, roles e least privilege — transversal a todas as provas | Todos |
| **VPC** | Rede, subnets, gateways, endpoints privados e conectividade entre serviços | CLF, DEA, SAA |
| **CloudFront** | CDN e acesso de baixa latência a conteúdo (imagens, modelos, APIs) | CLF, SAA |
| **CloudWatch** | Métricas, logs e alarmes para monitorar modelos, pipelines e endpoints | MLA, DEA, AIP |
| **CloudTrail** | Auditoria e trilha de chamadas à API (governança/compliance) | CLF, DEA, AIP |
| **KMS** | Criptografia de dados em repouso, gerenciamento de chaves e compliance | DEA, AIP, SCS |

---

## 7. Plano de renovação (recertificação — 3 anos)

Todas as certificações AWS expiram em **3 anos**. Estratégias:

- ✅ **Recertificar pela versão mais recente do exame** (fazer o exame atualizado).
- ✅ **Passar em um exame de nível superior** recertifica automaticamente as certificações de níveis anteriores (ex.: passar na **MLA-C01** renova o **AIF-C01**; passar em um Associate renova o CLF).
- ✅ **AWS Skill Builder Recertification** — novo mecanismo da AWS (2026) para manter a certificação por meio de formação contínua no Skill Builder, sem reprovar em prova.
- ✅ **Cloud Quest: Recertify Cloud Practitioner** — opção game-based para renovar o CLF.

**Checklist de renovação:**
- [ ] Manter as certificações com a mesma "família" para renovar em cadeia (AIF → MLA → AIP)
- [ ] Agendar a recertificação com pelo menos 60 dias de antecedência da validade
- [ ] Usar o cupom de **50% de desconto** no próximo exame (benefício de quem já é certificado)
- [ ] Acompanhar a data de validade no portal `aws.training/certification`

---

## 8. Dicas específicas de prova (dados/IA)

**Gerais:**
- Leia o **Exam Guide oficial** (docs.aws.amazon.com/aws-certification) — lá estão os pesos de domínio e o "escopo" exato; questões fora dele não caem.
- Reserve ~25–30% do tempo para revisão; a resposta correta em provas AWS costuma ser a **mais barata, mais segura e mais simples** ("least privilege", "least cost", "serverless first").
- Provas de dados/IA exigem raciocínio de cenário: leia o requisito **não-funcional** (latência, custo, compliance) — é ele que elimina alternativas.

**CLF-C02:** foco em billing/pricing, responsabilidades do modelo de responsabilidade compartilhada e diferença entre serviços core. Questões de IA são poucas — não estude fundo IA aqui.

**AIF-C01:** memorizar diferenças entre **IA generativa vs discriminativa**, o que é Foundation Model, técnicas de prompt (few-shot, zero-shot, chain-of-thought), **RAG**, fine-tuning vs prompt engineering, e **IA responsável** (bias, toxicidade, privacidade, custódia). Domine o **Bedrock** (modelos, Knowledge Bases, guardrails) e o papel do **SageMaker**.

**MLA-C01/C02:** prática vale mais que teoria — monte pipelines reais no SageMaker (Processing → Train → Transform → Model Registry → Endpoint) e estude **MLOps**: CI/CD (CodePipeline), Feature Store, SageMaker Pipelines, monitoramento de drift (data/model quality), escalabilidade (multi-AZ, autoscaling) e custo (instâncias spot). Atenção ao cronograma de migração para a C02.

**DEA-C01:** domine os **padrões de ingestão** (Kinesis p/ streaming vs Glue/EMR p/ batch), **arquitetura de data lake** (S3 + Lake Formation + Glue Catalog), Athena/Redshift Spectrum p/ consulta, e governança (KMS, IAM, CloudTrail). Questões de orquestração (Step Functions vs EventBridge vs MWAA/Airflow) são recorrentes.

**AIP-C01 (GenAI Developer Pro):** foque em **produção**: design de RAG robusto (chunking, embeddings, reranking, guardrails), **agentes** (Bedrock Agents, tool calling), avaliação de modelos (eval sets, modelos de avaliador), observabilidade, segurança (prompt injection, PII) e **otimização de custo** (tokens, modelo por tarefa, cache de prompts, microcredentials relacionadas: *Agentic AI Demonstrated* e *MLOps Demonstrated*).

**Custos totais da trilha de IA (sem cupom):** CLF $100 + AIF $100 + MLA $150 + AIP $300 = **US$ 650** (com o cupom de 50% a partir da 2ª certificação, o custo cai para ~US$ 400).

---

## Benchmarks e Comparações

### 1. Benchmark interno da trilha AWS

| Certificação | Código | Esforço (h) | Custo | Dificuldade (1–5) | Tempo típico de preparo |
|---|---|---|---|---|---|
| Cloud Practitioner | CLF-C02 | 40–60 h | US$ 100 | 1 | 1–2 meses |
| AI Practitioner | AIF-C01 | 50–70 h | US$ 100 | 2 | 2–3 meses |
| Machine Learning Engineer | MLA-C01/C02 | 120–150 h | US$ 150 | 4 | 3–4 meses |
| Data Engineer | DEA-C01 | 120–150 h | US$ 150 | 3 | 3–4 meses |
| Generative AI Developer | AIP-C01 | 200–250 h | US$ 300 | 5 | 5–7 meses |

### 2. Comparação entre clouds para IA

| Métrica | AWS | Azure | GCP |
|---|---|---|---|
| 1ª certificação de IA | AIF-C01 (50-70h) | AI-901 (20-30h) | Generative AI Leader (10-20h) |
| Custo trilha IA completa | ~US$ 400-650 | ~US$ 363-528 | ~US$ 398-523 |
| Esforço trilha IA completa | ~410-530h | ~175-255h | ~105-165h |
| Dificuldade das provas | Média-alta | Média | Alta (Professional) |
| Reconhecimento de mercado | Muito alto | Alto (enterprise/Microsoft) | Alto (data/ML) |
| Renovação | 3 anos | Fundamentals vitalícia; Associate 1 ano | 3 anos (renewal exam) |
| Salário médio EUA (2026) | Alto | Alto | Topo (~US$ 170-220k) |
| Melhor para | Startups, cloud-native, mercado amplo | Enterprise, Microsoft 365, órgãos públicos | Empresas data-heavy, ML profundo |

### 3. Benchmark de mercado IA 2026 (ordem de demanda)

IA generativa/agentes > engenharia de dados > ML/MLOps > analytics

### 4. Quando escolher AWS vs Azure vs GCP

- **AWS:** o time é cloud-native/startup, busca portfólio mais completo de IA (Fundational → Professional), ou precisa de reconhecimento amplo no mercado de trabalho.
- **Azure:** a empresa já é enterprise/Microsoft (Microsoft 365, Active Directory) ou é órgão público com ecossistema Microsoft.
- **GCP:** o objetivo é ML profundo e engenharia de dados pesada (BigQuery, Dataflow), com salário de topo nos EUA.
- **Custo/horas:** se o recurso mais escasso é tempo (não dinheiro), Azure/GCP entregam trilhas mais curtas.
- **Região geográfica:** mercados LATAM têm forte presença de AWS e Azure — avalie a demanda local por cada stack antes de escolher.

### 5. Ponto de vista AWS

- **Onde vence:** maior reconhecimento de mercado, portfólio de IA renovado em 2026 (AIF → MLA-C02 → AIP-C01), cupom de 50% para recertificação e renovação em cadeia (passar no exame superior renova os anteriores).
- **Onde perde:** é a trilha mais cara em horas (~410-530h vs ~105-255h das concorrentes); provas são mais orientadas a serviço/cenário e menos "ML-theory" que as do GCP, o que exige estudo prático intenso.

---

*Fonte: aws.amazon.com/certification (páginas oficiais dos exames CLF-C02, AIF-C01, MLA-C01, DEA-C01, AIP-C01 e MLS-C01) e docs.aws.amazon.com/aws-certification. Verifique sempre o exam guide oficial antes de agendar.*

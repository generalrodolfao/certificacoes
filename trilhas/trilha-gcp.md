# Trilha de Certificações Google Cloud — Dados e IA

> **Atualizado:** julho/2026 (pós Google Cloud Next '26).
> Catálogo verificado na página oficial de certificações da Google.
> Observação: após o Next '26 os exames estão sendo atualizados para refletir o **Gemini Enterprise Agent Platform** e o novo **Google Cloud Data Stack** — confira sempre o *exam guide* mais recente.
> Em 2026 o catálogo tem **14 certificações ativas** (2 Foundational, 3 Associate, 9 Professional), todas entregues via **Pearson VUE** (migração concluída em fev/2026).
> Existe ainda um ecossistema **gratuito/barato** de credenciais e badges (Cloud Skills Boost, Skillshop, Google AI Essentials, BigQuery Sandbox) — ver seção **"Certificações e badges gratuitos"**.

Esta trilha tem **foco em Inteligência Artificial** (maior demanda de mercado em 2026), com um braço alternativo em **Engenharia de Dados** e um **ponto de junção** entre os dois. Certificações Google valem **3 anos** e são renovadas via *renewal exam* (dentro da janela de elegibilidade).

---

## 1. Visão geral do ecossistema GCP

As certificações Google Cloud se organizam em **três níveis** — diferente da AWS, não usam "certification number" (ex.: SAA-C03); referem-se pelos nomes/siglas (ACE, PDE, PMLE).

| Nível | Certificações | Perfil do candidato | Estilo de prova |
|---|---|---|---|
| **Foundational** | Cloud Digital Leader, Generative AI Leader | Qualquer pessoa, sem pré-requisito técnico | Conceitos, negócio, ofertas de produto |
| **Associate** | Associate Cloud Engineer, Data Practitioner, Workspace Admin | 6+ meses de experiência prática | Operação: implementar, configurar, monitorar |
| **Professional** | Architect, Data Engineer, Machine Learning Engineer, DevOps, Security, Network, Developer, Database | 3+ anos na área (1+ no foco) | **Cenários longos**, múltiplas opções "plausíveis", eliminação por trade-offs |

O catálogo completo (2026) tem **14 certificações**: 2 Foundational (Cloud Digital Leader, Generative AI Leader), 3 Associate (Associate Cloud Engineer, Data Practitioner, Google Workspace Administrator) e 9 Professional (Cloud Architect, Data Engineer, Machine Learning Engineer, DevOps, Security, Network, Developer, Database, Workspace Administrator).

**Características comuns das provas:**
- 50–60 questões de múltipla escolha, ~2 horas (fundamentais: 90 min).
- Profissionais são **case-based**: leia o cenário, ignore distratores, escolha a solução mais "Google-like".
- **Custo:** US$ 99 (fundamentais), US$ 125 (associate), US$ 200 (professional).
- Idiomas: português disponível na maioria (Data Practitioner: só EN/JA).
- Entrega: online proctorada (OnVUE) ou em centro Pearson VUE.

---

## 2. Trilha principal: IA (ênfase de mercado)

```
[Fase 1] Cloud Digital Leader  →  [Fase 2] ACE (opcional)  →  [Fase 3] Prof. Machine Learning Engineer  →  [Fase 4] Generative AI Leader
   (fundamentos)                    (operação prática)          (NÚCLEO: Vertex AI / MLOps)                    (GenAI / Gemini / agentes)
```

### Fase 1 — Cloud Digital Leader (CDL)
Porta de entrada: fundamentos de nuvem + visão dos principais produtos GCP. **Pule direto para a Fase 3** se você já domina outra nuvem (AWS/Azure) e tem anos de experiência.

### Fase 2 — Associate Cloud Engineer (ACE) — *opcional, mas recomendado*
Dá operação prática real (gcloud, IAM, VPC, Cloud Run, GKE, Storage) — exatamente o "chão" que as provas Professional cobram por cima. Quem vem de outra nuvem pode pular.

### Fase 3 — Professional Machine Learning Engineer (PMLE) — **NÚCLEO**
Certificação mais valorizada para quem trabalha com ML/IA em produção. Cobre **Vertex AI** de ponta a ponta: datasets, treino, AutoML, pipelines (KFP), Vertex AI Model Registry, Vertex AI Endpoints, BigQuery ML, e **MLOps**. Com o Next '26, o exame passa a incluir **Gemini Enterprise Agent Platform** (agentes) e GenAI aplicada.

### Fase 4 — GenAI / Gemini
Não existe (até hoje) uma *Professional* dedicada exclusivamente a GenAI no catálogo oficial. O que existe:
- **Generative AI Leader** (foundational) — visão de negócio: fundamentos de GenAI, ofertas do Google Cloud, técnicas para melhorar a saída dos modelos e estratégia empresarial.
- **Conteúdo técnico de GenAI/Gemini** (RAG, agentes, Vertex AI Agent Builder, Model Garden, grounding) é absorvido pelo **Professional ML Engineer**, que está sendo atualizado após o Next '26.

> 💡 **Recomendação:** faça a trilha **CDL → PMLE → Generative AI Leader**. O par PMLE + GenAI Leader cobre o técnico e o estratégico da onda GenAI.

---

## 3. Trilha alternativa: Dados (braço paralelo)

```
[Fase 1] Cloud Digital Leader  →  [Fase 2] Data Practitioner (associate, novo)  →  [Fase 3] Professional Data Engineer
```

- **Data Practitioner** (associate, lançada recentemente) — primeira certificação de dados de nível associate: preparar/ingerir dados, analisar e apresentar, orquestrar pipelines, gerenciar dados. 6+ meses recomendados.
- **Professional Data Engineer (PDE)** — o "BigQuery engineer": design de armazenamento (BigQuery, Cloud Storage, Bigtable, Spanner), pipelines em escala (Dataflow, Pub/Sub, Spark), orquestração (Composer/Dataform), governança e custo.

> Quem quer **IA é servido pelos dados**: a maioria das questões de PMLE usa BigQuery/Dataflow como contexto. Aprofundar dados só agrega.

---

## 4. Detalhamento por certificação

### Resumo comparativo

| Certificação | Nível | Duração | Custo | Esforço estimado | Dificuldade (1–5) | Pré-requisitos |
|---|---|---|---|---|---|---|
| Cloud Digital Leader | Foundational | 90 min | US$ 99 | 15–25 h | 1 | Nenhum |
| Generative AI Leader | Foundational | 90 min | US$ 99 | 10–20 h | 1 | Nenhum |
| Associate Cloud Engineer | Associate | 2 h | US$ 125 | 60–100 h | 3 | 6+ meses GCP (recomendado) |
| Data Practitioner | Associate | 2 h | US$ 125 | 40–60 h | 2 | 6+ meses dados no GCP |
| Professional Cloud Architect | Professional | 2 h | US$ 200 | 80–140 h | 4 | 3+ anos, 1+ ano em arquitetura |
| Professional Data Engineer | Professional | 2 h | US$ 200 | 80–120 h | 4 | 3+ anos, 1+ ano em dados |
| Professional ML Engineer | Professional | 2 h | US$ 200 | 80–120 h | 5 | 3+ anos, 1+ ano em ML/IA |
| Professional Cloud Developer | Professional | 2 h | US$ 200 | 60–100 h | 3 | 3+ anos, 1+ ano em apps |
| Professional Cloud Security Engineer | Professional | 2 h | US$ 200 | 80–120 h | 4 | 3+ anos, 1+ ano em segurança |
| Professional Cloud Database Engineer | Professional | 2 h | US$ 200 | 60–100 h | 3 | 3+ anos, 1+ ano em bancos de dados |
| Professional Cloud DevOps Engineer | Professional | 2 h | US$ 200 | 60–100 h | 3 | 3+ anos, 1+ ano em DevOps/CI-CD |

---

### 4.1 Cloud Digital Leader (CDL)

- **Conteúdo:** transformação digital, inovação de dados, IA generativa na Google, infraestrutura e segurança/aplicações, migração para nuvem, custos e operação.
- **Domínios (guia oficial):** Digital Transformation with Google Cloud · Innovating with Data & Google Cloud · Infrastructure & Application Modernization · Security & Operations.
- **Recursos:** *Google Cloud Fundamentals* no Cloud Skills Boost; exam guide oficial; sample questions oficiais.
- **Simulados:** sample questions da Google; Whizlabs CDL; testes do Google Cloud Learn.
- **Dica:** prova conceitual e de negócio; decore o "job de cada produto" (o que é BigQuery, o que é Looker, o que é Vertex AI).

### 4.2 Generative AI Leader (NOVO, 2025/26)

- **Nível:** Foundational — para qualquer cargo, sem experiência técnica.
- **Domínios oficiais:**
  1. Fundamentos de IA generativa
  2. Ofertas de GenAI do Google Cloud (Gemini, Vertex AI, Model Garden)
  3. Técnicas para melhorar a saída dos modelos (prompting, grounding, RAG, fine-tuning)
  4. Estratégias de negócio para soluções GenAI bem-sucedidas (governança, custo, responsabilidade)
- **Idiomas:** inclui **português**. Formato: 50–60 questões, US$ 99, 90 min.
- **Recursos:** *Generative AI Leader learning path* (Cloud Skills Boost), Study Guide oficial em PDF, sample questions oficiais.
- **Simulados:** pouco material no mercado ainda; use o sample oficial + estudo do Study Guide.
- **Dica:** prova de **estratégia/negócio**, não de código. Saiba diferenciar RAG vs fine-tuning, alucinação, avaliação de GenAI e o case de uso certo para cada oferta.
- **Custo real (2026):** o **learning path oficial é GRÁTIS** (7–8 h no Cloud Skills Boost, sem custo); o **exame custa US$ 99** — treino grátis, certificado pago. Disponível em PT-BR.

### 4.3 Associate Cloud Engineer (ACE)

- **Domínios (peso aproximado):** Set up & configure cloud projects (25%) · Plan & configure compute (24%) · Deploy & implement workloads (26%) · Ensure successful operation of workloads (10%) · Configure access & security (15%).
- **Pré-requisito recomendado:** 6+ meses de prática com GCP.
- **Recursos:** *Google Cloud Engineer learning path* (skills.google / Cloud Skills Boost) com labs; exam guide; sample questions.
- **Simulados:** Whizlabs ACE, practice exams da Udemy, ExamTopics (usar com cautela — revisar respostas).
- **Dica:** prova de **mão na massa** — saiba comandos `gcloud`, diferença IAM roles vs members, e quando usar Cloud Run vs GKE vs Compute Engine. Faça TODOS os labs do learning path.

### 4.4 Data Practitioner (Associate — NOVO)

- **Domínios oficiais:**
  1. Preparar e ingerir dados
  2. Analisar e apresentar dados
  3. Orquestrar pipelines de dados
  4. Gerenciar dados (governança, segurança, custo)
- **Idiomas:** inglês e japonês (não há PT-BR).
- **Pré-requisito recomendado:** 6+ meses lidando com dados no Google Cloud. Formato: 50–60 questões, US$ 125, 2 h.
- **Recursos:** *Data Practitioner learning path* (Cloud Skills Boost), exam guide oficial (PDF), sample questions.
- **Simulados:** material ainda escasso; complemente com questões de BigQuery/Dataform do PDE.
- **Dica:** porta de entrada barata para a área de dados; cobre BigQuery básico, Dataform, Composer, Looker Studio e governança (Data Catalog, IAM em datasets).

### 4.5 Professional Data Engineer (PDE)

- **Domínios (guia atual, verificar após Next '26):**
  1. Desenhar e construir sistemas de processamento de dados (~26%)
  2. Construir e operacionalizar infraestrutura de processamento (~18%)
  3. Desenhar e construir pipelines de processamento (~26%)
  4. Gerenciar, monitorar e fazer troubleshooting (~14%)
  5. Desenhar e construir sistemas de armazenamento big data (~16%)
- **Tecnologias centrais:** BigQuery (99% certo de cair), Dataflow/Apache Beam, Pub/Sub, Cloud Storage, Dataform, Composer/Airflow, Dataproc/Spark, Bigtable, Spanner.
- **Pré-requisito:** 3+ anos de experiência na indústria, 1+ ano desenhando/gerenciando soluções de dados.
- **Recursos:** *Professional Data Engineer learning path* (Cloud Skills Boost); docs de BigQuery/Dataflow; exam guide oficial.
- **Simulados:** Whizlabs PDE, Udemy "GCP Data Engineer practice exams", Google sample questions.
- **Dica:** é a prova mais "BigQuery" do mercado — domine SQL avançado, particionamento/clustering, slots, BI Engine e os padrões de ingestão (storage vs streaming).

### 4.6 Professional Machine Learning Engineer (PMLE) — **NÚCLEO DA TRILHA IA**

- **Domínios (guia atual, verificar após Next '26):**
  1. Arquitetar soluções de ML (~14%)
  2. Desenvolver modelos de ML (~29%)
  3. Automatizar e orquestrar pipelines de ML (~29%)
  4. Resolver problemas de negócio com ML (~14%)
  5. Desenvolver infraestrutura que suporta ML (~14%)
- **Tecnologias centrais:** Vertex AI (datasets, Training, AutoML, Pipelines/KFP, Model Registry, Endpoints, Feature Store), BigQuery ML, Kubeflow, Vertex AI Agent Builder / **Gemini Enterprise Agent Platform** (após Next '26), CI/CD de ML, monitoramento de drift.
- **Pré-requisito:** 3+ anos de experiência, 1+ ano projetando/implementando modelos em produção.
- **Recursos:** *Professional ML Engineer learning path* (Cloud Skills Boost); docs Vertex AI; exam guide oficial; cursos do DeepLearning.AI de MLOps.
- **Simulados:** Whizlabs PMLE, Udemy "GCP Machine Learning Engineer practice exam", Google sample questions.
- **Dica:** o exame **não é de matemática** — é de **arquitetura de MLOps**: quando usar AutoML vs treino customizado, quando usar pre-trained (Gemini/PaLM) vs fine-tuning, Vertex Pipelines vs Cloud Composer, e métricas de monitoramento (drift, accuracy decay).

### 4.7 Professional Cloud Architect (PCA) — *opcional, mas o mais reconhecido do catálogo*

- **Para quem:** quer dominar o ecossistema GCP além de dados/IA e ter o credential mais "respeitado" do mercado (mediana salarial EUA ~US$ 175-220k). Não é obrigatória na trilha de dados/IA, mas fecha o perfil de arquiteto.
- **Formato:** 50–60 questões, 2 h, US$ 200, com **case studies publicados com antecedência** (Mountkirk Games, EHR Healthcare, TerramEarth etc.) que somam peso alto (~20-30% da prova).
- **Conteúdo:** design de soluções (compute, storage, rede, segurança), trade-offs custo × performance × disponibilidade, migração/modernização, SRE/SLO/RTO-RPO.
- **Dica:** não é trivia de serviços — é **decisão de arquitetura** com alternativas "todas plausíveis". Estude os case studies publicados com antecedência; a resposta certa quase sempre é a mais *managed* e *cost-effective*.
- **Posição na trilha:** após PDE ou PMLE. Quem já fez ACE pula direto. Reforça o mesmo raciocínio "Google-like" cobrado nas outras Professional.

### 4.8 Professional Cloud Developer (PCD) — *opcional, complementa produtos de IA*

- Apps cloud-native em Cloud Run, App Engine, GKE e Cloud Functions; **APIs de GenAI** (Gemini), CI/CD, observabilidade (Cloud Trace, Cloud Logging).
- **Para quem:** vai construir produtos/APIs em cima de modelos e agentes (servir inferência, camadas de app). Não é central para o braço de dados/ML puro.
- Formato: 50–60 questões, 2 h, US$ 200.

### 4.9 Professional Cloud Security Engineer (PCSE) — *opcional, valor em empresas reguladas*

- IAM avançado, VPC Service Controls, Cloud KMS, Security Command Center, controle de acesso a dados e auditoria.
- **Para quem:** atua com dados sensíveis/regulados (fintech, saúde, governo) — o controle de acesso a BigQuery/datasets é tema recorrente. Complementa governança do PDE.
- Formato: 50–60 questões, 2 h, US$ 200. Par com a PCA é a dupla padrão em contratos federais/governo.

### 4.10 Professional Cloud Database Engineer (PCDBE) — *opcional, reforça o braço de dados*

- Cloud SQL, Spanner, Firestore, Bigtable + BigQuery: design, migração, desempenho e disponibilidade de bancos.
- **Para quem:** trabalha com camada transacional além do analytics. Se o foco é 100% BigQuery/Dataflow, o PDE cobre o essencial; o PCDBE agrega quando o problema envolve OLTP em escala.
- Formato: 50–60 questões, 2 h, US$ 200.

### 4.11 Professional Cloud DevOps Engineer (PCDE) — *opcional, foco MLOps*

- CI/CD (Cloud Build, Cloud Deploy), SRE, entrega contínua e observabilidade.
- **Para quem:** quer aprofundar o lado operacional do PMLE — pipelines de entrega contínua de modelos se beneficiam diretamente desses conceitos.
- Formato: 50–60 questões, 2 h, US$ 200.

---

### Certificações e badges gratuitos

> O que é realmente **GRÁTIS**, o que é **BARATO** e o que **NÃO é**. A trilha paga (US$ 99-200/exame) continua sendo o reconhecimento formal; abaixo, as credenciais para construir perfil e praticar sem (ou com pouco) dinheiro.

| Credencial | Onde | Custo (2026) | O que rende | Validade |
|---|---|---|---|---|
| Skill badges de Generative AI / Gemini | Cloud Skills Boost (skills.google) | **GRÁTIS** em cursos selecionados; challenge labs exigem créditos/assinatura | Badge digital Google (compartilhável no LinkedIn) | permanente |
| Generative AI Leader — learning path | Cloud Skills Boost | **GRÁTIS** (7–8 h, treino sem custo) | Preparação oficial para o exame | — |
| Google AI Essentials | Coursera / skills.google | **BARATO**: audit grátis (sem certificado); certificado ~US$ 49/mês (financial aid → US$ 0) | Certificado de conclusão Google | não expira |
| Google Analytics (GA4) + Google Ads (Search, Display, Video, Shopping, Apps, Measurement) | Skillshop | **GRÁTIS** (100%) | Certificados Google | 1 ano |
| Google Data Analytics Professional Certificate | Coursera | **BARATO**: ~US$ 49/mês (~US$ 147-294 no total); financial aid → US$ 0 | Certificado Google Career | não expira |
| BigQuery Sandbox | console.cloud.google.com | **GRÁTIS** (1 TB/mês de consulta, 10 GB de armazenamento, sem cartão) | Prática real de SQL | dados expiram em 60 dias |
| Google Cloud free trial | Google Cloud | **GRÁTIS** (US$ 300 / 90 dias) | Ambiente GCP completo | 90 dias |

- **Cloud Skills Boost (skills.google):** o nível gratuito cobre cursos selecionados e labs "No cost", e o **learning path de Generative AI é grátis**. Porém, **skill badges com challenge lab exigem créditos ou assinatura (~US$ 29/mês ou US$ 299/ano)**. Em eventos (Google Cloud Next, I/O, campanhas "30 Days of Google Cloud") a Google distribui códigos gratuitos de acesso — vale cadastrar e ficar de olho.
- **Generative AI Leader:** confirmado em 2026 — **treino grátis, exame pago (US$ 99)**. O learning path oficial (7–8 h) é sem custo; o certificado em si é pago.
- **Google AI Essentials (Coursera):** em 2026 está em **português (PT-BR)** e quem se inscreve ganha **3 meses de Google AI Pro grátis**. São ~4-5 h, 5 módulos de letramento em IA (prompting, uso responsável). Não substitui certificação técnica — é porta de entrada para a Fase 1.
- **Skillshop é 100% gratuito** e as certificações de **Google Analytics (GA4)** e **Google Ads** são as de maior peso prático para perfil de dados/analytics. Valem **1 ano** (renovar). Observação: as versões "professional" de Google Ads podem passar a ser pagas no futuro — as fundamentals seguem gratuitas.
- **Gemini Academy:** não existe "Gemini Academy" como certificação formal no catálogo Google Cloud. O que existe são **cursos/badges gratuitos de Gemini** no Cloud Skills Boost e Coursera: *Gemini for Google Cloud* (trilha na Coursera), *Gemini for Data Scientists and Analysts*, *Gemini for Application Developers*, *Gemini for Cloud Architects* — todos com badge. (Há ainda o *Gemini Certified Educator*, gratuito, mas voltado a educadores — fora do perfil dados/IA.)
- **Google Cloud Innovators Program:** cadastro gratuito com acesso a eventos, conteúdo exclusivo e, ocasionalmente, **vouchers de exame** (incluindo descontos de 50% via desafios "Learn & Earn" e parceiros). Vale registrar.
- **Resumo prático:** para o caminho dados/IA, o combo **gratuito = Skillshop (GA4/Ads) + badges GenAI/Gemini + BigQuery Sandbox + learning path do GenAI Leader**, e o **barato = Google AI Essentials (US$ 49) e o Google Data Analytics Certificate (US$ 49/mês)**.

---

## 5. SQL e Python para o caminho GCP

**SQL** é a linguagem que aparece em **todas** as provas de dados/IA do GCP (Data Practitioner, PDE, PMLE) — quase tudo cai em cima de BigQuery. **Python** é a linguagem do Vertex AI: treino, pipelines (KFP) e as client libraries (`google-cloud-bigquery`, `google-cloud-aiplatform`) são Python. Não são certificações separadas na trilha, são **pré-requisitos de fato**.

### SQL — BigQuery (o que estudar e onde)

- **BigQuery Sandbox (GRÁTIS):** prática de SQL real **sem cartão de crédito** — 1 TB/mês de consulta e 10 GB de armazenamento (dados expiram em 60 dias). Consulte datasets públicos (e.g., o dataset público de nomes, criptomoedas, GitHub) direto no console.
- **Cursos gratuitos:** *Introduction to SQL for BigQuery and Cloud SQL* (Coursera, ~2 h, grátis); *Working with BigQuery* (Coursera, guided project grátis); *BigQuery for Data Analysts* (Coursera/Google Cloud, tem versão gratuita de conteúdo); labs de BigQuery dos learning paths de Data Practitioner e PDE no Cloud Skills Boost.
- **O que estudar:** SELECT/JOIN/subqueries → CTEs e **window functions** → particionamento e clustering → slots e custo de consulta → **BigQuery ML** (`CREATE MODEL` em SQL). São exatamente os temas do PDE.
- **Ferramenta:** `bq` CLI para quem faz ACE/PDE; console BigQuery Studio (SQL + notebooks + Spark em um só lugar em 2026).

### Python — Vertex AI / ML (o que estudar e onde)

- **Cursos gratuitos:** Kaggle Learn (Python, Pandas, ML — grátis); *Gemini for Data Scientists and Analysts* (skills.google, grátis, com badge); cursos da DeepLearning.AI sobre MLOps/Vertex AI.
- **Caminho barato oficial:** *Google Data Analytics Advanced Certificate* (Coursera, US$ 49/mês) — a sequência da Google que adiciona **Python**, estatística e noções de ML ao Google Data Analytics Certificate.
- **O que estudar:** pandas/numpy para dados, scikit-learn para ML clássico, e as client libraries `google-cloud-bigquery` e `google-cloud-aiplatform` (Vertex AI SDK: datasets, treino, predição, pipelines); notebooks em Colab (grátis) ou Vertex AI Workbench.
- **Onde praticar:** Colab (grátis) + BigQuery via Python + Vertex AI com os US$ 300 do free trial.

> 💡 **Ordem sugerida:** SQL (BigQuery Sandbox) → Python (Kaggle/Colab) → depois entre na Fase 2 (Data Practitioner) e Fase 3 (PDE/PMLE). A maioria das questões dessas provas é resolvida com SQL fluente + noção de pipeline em Python.

---

## 6. Ponto de junção dos dois braços

```
                     Cloud Digital Leader (base comum)
                                  │
              ┌───────────────────┴───────────────────┐
              ▼                                       ▼
    Data Practitioner (associate)          ACE (associate, opcional)
              │                                       │
              ▼                                       ▼
      Professional Data Engineer        Professional ML Engineer  ──►  Generative AI Leader
              │                                       │
              └───────────────► PMLE ◄────────────────┘
   (dados bem modelados são a fundação de qualquer sistema de IA)
```

- **O PDE é a base de dados do PMLE:** quase todo pipeline de ML no GCP começa em BigQuery/Dataflow/Pub/Sub. Fazer o PDE antes fortalece muito o PMLE.
- **Se o objetivo é IA e o tempo é curto:** faça CDL → PMLE → Generative AI Leader. O PDE fica para depois.
- **GenAI é o novo centro de gravidade:** tanto PDE quanto PMLE estão sendo atualizados para o Google Data Stack + Gemini Enterprise Agent Platform do Next '26. Quem domina dados + MLOps + agentes vira o perfil mais completo do mercado.

---

## 7. Tecnologias-chave que caem na prova

| Tecnologia | Onde cai | O que saber |
|---|---|---|
| **Vertex AI** | PMLE | Ciclo completo: datasets → treino → pipelines → registry → endpoints → monitoramento |
| **Gemini / GenAI** | PMLE, GenAI Leader | RAG, grounding, Model Garden, Vertex AI Agent Builder / Agent Platform, avaliação de alucinação |
| **BigQuery** | PDE, PMLE, Data Practitioner | SQL, particionamento/clustering, slots, BigQuery ML, BI Engine, streaming vs batch |
| **Dataflow** | PDE, PMLE | Apache Beam, pipeline streaming/batch, janelamento, exatamente-uma vez |
| **Pub/Sub** | PDE, PMLE | Assinaturas, retenção, at-least-once, push vs pull, mensagens de eventos |
| **Cloud Storage** | Todas | Classes de armazenamento, lifecycle, buckets, objetos imutáveis |
| **IAM** | Todas | Roles vs members, princípio do menor privilégio, service accounts, grupos de segurança |
| **VPC** | ACE, PDE, PMLE | Subnets, firewall, Private Service Connect, VPC peering |
| **Cloud Run** | ACE, PMLE | Serverless para servir modelos/APIs, escala a zero, autoscale por concorrência |
| **GKE** | ACE, PMLE | Pods, deployments, autoscaling, GPU nodes, tolerations |
| **MLOps** | PMLE | CI/CD de ML, Vertex Pipelines, drift, data & model versioning, feature store |

---

## 8. Dicas específicas de prova (diferenciais vs AWS/Azure)

1. **Leia o cenário inteiro antes das alternativas.** As provas Google desenham respostas todas "plausíveis"; o certo é o mais *cost-effective*, *serverless* e *managed* — a filosofia Google é "menos infraestrutura, mais produto gerenciado".
2. **Regra dos "nãos":** elimine alternativas que envolvem gerenciar servidores/instâncias quando há opção serverless (Cloud Run vs GKE vs VMs).
3. **Não é teste de comandos decorados, mas de decisão.** No ACE pode cair `gcloud` básico; no PMLE/PDE, quase nunca. Foque em **qual produto usar em qual situação**.
4. **Escolha entre *migrate* vs *modernize*:** se um data warehouse on-prem aparece, a resposta "certa" quase sempre é BigQuery (não levantar Hadoop/Cloudera, não usar Dataproc se dá para BigQuery).
5. **MLOps de verdade:** questões de PMLE punem quem treina modelos à mão — a resposta certa usa **Vertex Pipelines (Kubeflow)**, **Vertex AI Model Registry** e **Vertex Endpoints**, não notebooks + cron.
6. **GenAI:** quando o cenário fala em conversar com documentos/corpus próprio → **RAG/grounding** (não fine-tuning); quando fala em adaptar tom/estilo/domínio com exemplos → prompt engineering ou fine-tuning. Model Garden para escolher modelos; Agent Platform/Agent Builder para agentes.
7. **Custo é um fator de decisão explícito** — o enunciado quase sempre diz "cost-effective"; respostas caras (VMs grandes, clusters sempre ligados) caem fora.
8. **Fluency em inglês técnico ajuda** se fizer em PT: os nomes de produtos ficam em inglês mesmo. Marque a opção em português apenas se for fluente o suficiente para não se perder.
9. **Valide com os simulados do próprio Cloud Skills Boost** antes de pagar o exame; os simulados de terceiros (Whizlabs/Udemy) são bons para treinar ritmo, mas as questões oficiais são mais cenário-based.
10. **Renove** — todos valem 3 anos e a Google libera *renewal exams* gratuitos dentro da janela; não deixe vencer.

---

## Checklist de preparação (percurso recomendado)

- [ ] Definir objetivo: **IA (PMLE)** ou **Dados (PDE)** — ou ambos, começando por dados
- [ ] **CDL** — fazer o learning path + sample questions + simulado (1–2 semanas)
- [ ] *(Opcional)* **ACE** — labs práticos de `gcloud`, IAM, VPC, Cloud Run/GKE (3–5 semanas)
- [ ] **PDE ou PMLE** — learning path completo no Cloud Skills Boost com TODOS os labs (6–8 semanas)
- [ ] Estudar exam guide oficial e dominar os domínios de maior peso (desenvolvimento/orquestração)
- [ ] Fazer 2–3 simulados completos cronometrados (2h, 50–60 questões)
- [ ] Rever tecnologias-chave da seção 7 antes do exame
- [ ] *(Opcional, se IA)* **Generative AI Leader** — Study Guide + sample oficial (1 semana)
- [ ] Agendar exame (online OnVUE ou centro Pearson VUE) e marcar renewal na agenda (3 anos)

> **Mantra final:** na Google, a resposta certa é quase sempre a **mais gerenciada, serverless e de menor custo operacional** — com **Vertex AI** para IA, **BigQuery** para dados e **cloud nativa** para o resto.

---

## Benchmarks e Comparações

> Padrão do time Dados & IA (2026) — números de referência para decidir onde e como certificar.

### 1. Benchmark interno da trilha GCP

> Google não usa códigos numéricos (como SAA-C03): as certificações são referidas por siglas/nomes (CDL, ACE, PDE, PMLE).

| Certificação | Código/Sigla | Esforço (h) | Custo | Dificuldade (1–5) | Validade |
|---|---|---|---|---|---|
| Cloud Digital Leader | CDL | 15–25 h | US$ 99 | 1 | 3 anos |
| Generative AI Leader | GenAI Leader | 10–20 h | US$ 99 | 1 | 3 anos |
| Associate Cloud Engineer | ACE | 60–100 h | US$ 125 | 3 | 3 anos |
| Data Practitioner | Data Practitioner | 40–60 h | US$ 125 | 2 | 3 anos |
| Professional Data Engineer | PDE | 80–120 h | US$ 200 | 4 | 3 anos |
| Professional ML Engineer | PMLE | 80–120 h | US$ 200 | 5 | 3 anos |

---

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

---

### 3. Benchmark de mercado IA 2026

Ordem de demanda do mercado (padrão do time): **IA generativa/agentes > engenharia de dados > ML/MLOps > analytics**.

A trilha GCP está alinhada a essa ordem: a **Generative AI Leader** cobre GenAI/agentes no nível de negócio, o **PMLE** (reformulado após o Next '26 com o **Gemini Enterprise Agent Platform**) cobre o técnico de agentes/GenAI, e **Data Practitioner/PDE** sustentam a engenharia de dados que alimenta tudo.

---

### 4. Quando escolher AWS vs Azure vs GCP

Critérios de decisão (em ordem de peso):

- **Mercado da sua região:** pesquise as vagas de IA/dados locais — qual cloud aparece mais nos requisitos (no Brasil, AWS lidera em volume; GCP aparece em empresas data-heavy e startups de IA).
- **Stack atual:** se você/empresa já usa uma das clouds, ela é a escolha óbvia — você pratica de graça e certifica no que já vive.
- **Afinidade técnica e objetivo de carreira:** AWS = granularidade + mercado amplo; Azure = integração Microsoft/enterprise; GCP = respeito técnico e profundidade em ML/teoria.
- **Perfil do empregador:** startups/cloud-native tendem a AWS; enterprise, órgãos públicos e empresas Microsoft tendem a Azure; empresas data-heavy e times de ML/Vertex tendem a GCP.
- **Orçamento de tempo:** se o tempo é curto, a trilha GCP de IA (~105-165h) e a do Azure (~175-255h) são mais rápidas que a da AWS (~410-530h).

---

### 5. Ponto de vista GCP

**Onde a trilha GCP vence:**
- **Provas Professional mais respeitadas do mercado em ML/teoria** — o PMLE exige raciocínio profundo de arquitetura de MLOps e GenAI (pós Next '26, inclui agentes via Gemini Enterprise Agent Platform).
- **Salários de topo** — GCP lidera a faixa salarial média nos EUA (~US$ 170-220k).
- **Generative AI Leader é a 1ª certificação de IA mais rápida do mercado** (10-20h) e inclui português — ótima porta de entrada.
- **Renovação gratuita via renewal exam** — todos os certificados valem 3 anos e a renovação é feita por reexame na janela de elegibilidade, sem custo.
- **Trilha IA enxuta** — menor esforço estimado das três clouds (~105-165h).
- **Ecossistema gratuito/barato de aprendizado** — badges e learning paths gratuitos no Cloud Skills Boost (incluindo o treino do Generative AI Leader), certificações Skillshop (GA4/Google Ads) 100% grátis, Google AI Essentials barato (~US$ 49) e BigQuery Sandbox grátis para praticar SQL sem cartão. É a cloud com a porta de entrada de menor custo.

**Onde a trilha GCP perde:**
- **Provas mais difíceis e pesadas** — o estilo case-based Professional com distratores plausíveis exige mais preparo (12-20 semanas) e punição maior a quem decora em vez de decidir.
- **Menos vagas que a AWS no Brasil** — o volume de oportunidades pedindo GCP é menor no mercado nacional.
- **Menos reconhecimento em ambientes enterprise Microsoft** — onde o Azure (e a integração com Microsoft 365/Foundry) domina.

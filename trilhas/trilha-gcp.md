# Trilha de Certificações Google Cloud — Dados e IA

> **Atualizado:** julho/2026 (pós Google Cloud Next '26).
> Catálogo verificado na página oficial de certificações da Google.
> Observação: após o Next '26 os exames estão sendo atualizados para refletir o **Gemini Enterprise Agent Platform** e o novo **Google Cloud Data Stack** — confira sempre o *exam guide* mais recente.

Esta trilha tem **foco em Inteligência Artificial** (maior demanda de mercado em 2026), com um braço alternativo em **Engenharia de Dados** e um **ponto de junção** entre os dois. Certificações Google valem **3 anos** e são renovadas via *renewal exam* (dentro da janela de elegibilidade).

---

## 1. Visão geral do ecossistema GCP

As certificações Google Cloud se organizam em **três níveis** — diferente da AWS, não usam "certification number" (ex.: SAA-C03); referem-se pelos nomes/siglas (ACE, PDE, PMLE).

| Nível | Certificações | Perfil do candidato | Estilo de prova |
|---|---|---|---|
| **Foundational** | Cloud Digital Leader, Generative AI Leader | Qualquer pessoa, sem pré-requisito técnico | Conceitos, negócio, ofertas de produto |
| **Associate** | Associate Cloud Engineer, Data Practitioner, Workspace Admin | 6+ meses de experiência prática | Operação: implementar, configurar, monitorar |
| **Professional** | Architect, Data Engineer, Machine Learning Engineer, DevOps, Security, Network, Developer, Database | 3+ anos na área (1+ no foco) | **Cenários longos**, múltiplas opções "plausíveis", eliminação por trade-offs |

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

| Certificação | Nível | Duração | Custo | Esforço estimado | Pré-requisitos |
|---|---|---|---|---|---|
| Cloud Digital Leader | Foundational | 90 min | US$ 99 | 15–25 h | Nenhum |
| Generative AI Leader | Foundational | 90 min | US$ 99 | 10–20 h | Nenhum |
| Associate Cloud Engineer | Associate | 2 h | US$ 125 | 60–100 h | 6+ meses GCP (recomendado) |
| Data Practitioner | Associate | 2 h | US$ 125 | 40–60 h | 6+ meses dados no GCP |
| Professional Data Engineer | Professional | 2 h | US$ 200 | 80–120 h | 3+ anos, 1+ ano em dados |
| Professional ML Engineer | Professional | 2 h | US$ 200 | 80–120 h | 3+ anos, 1+ ano em ML/IA |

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

---

## 5. Ponto de junção dos dois braços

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

## 6. Tecnologias-chave que caem na prova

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

## 7. Dicas específicas de prova (diferenciais vs AWS/Azure)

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
- [ ] Rever tecnologias-chave da seção 6 antes do exame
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

**Onde a trilha GCP perde:**
- **Provas mais difíceis e pesadas** — o estilo case-based Professional com distratores plausíveis exige mais preparo (12-20 semanas) e punição maior a quem decora em vez de decidir.
- **Menos vagas que a AWS no Brasil** — o volume de oportunidades pedindo GCP é menor no mercado nacional.
- **Menos reconhecimento em ambientes enterprise Microsoft** — onde o Azure (e a integração com Microsoft 365/Foundry) domina.

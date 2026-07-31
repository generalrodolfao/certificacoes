# Trilha de Certificações Microsoft Azure — Dados & Inteligência Artificial

> **Atualizado em julho/2026** — catálogo verificado no Microsoft Learn e anúncios oficiais (Skills Hub Blog / Tech Community).
> ⚠️ **Correções importantes em relação ao que circula na internet:** a **AI-102** (Azure AI Engineer) foi aposentada em 30/06/2026 e substituída por **AI-103** (Azure AI Apps and Agents Developer), **não** por AI-300. A **AI-300** é a certificação de **MLOps Engineer**, substituta da **DP-100** (Data Scientist). E a **DP-203** (Data Engineer) foi substituída pela **DP-700** (Fabric Data Engineer) — a **DP-100 não virou DP-700**. Antes de comprar material, confira sempre o status no Learn.

---

## 1. Visão geral do ecossistema Microsoft (role-based)

As certificações Microsoft são **role-based**: cada exame valida uma função real de mercado. Três camadas:

| Nível | Descrição | Validade | Exemplos |
|---|---|---|---|
| **Fundamentals** | Alfabetização em cloud/IA/dados, sem exigir experiência técnica. Uma prova, conceitual. | **Não expiram** (vitalícias) | AZ-900, AI-901, DP-900, AB-900 |
| **Associate** | Papel técnico operacional (engenheiro, analista, desenvolvedor). Uma prova por função. | Expira em 1 ano; renovação gratuita online | AI-103, AI-300, DP-700, DP-600, DP-300, AB-620 |
| **Expert / Specialty** | Arquitetura e especializações (Azure Solutions Architect AZ-305, Cybersecurity Architect SC-100, Agentic AI Architect AB-100). | Expira em 1 ano; renovação gratuita | AZ-305, SC-100, AB-100 |

**Tendência de mercado (2026):** a Microsoft está **reconstruindo todo o portfólio em torno de IA generativa, agentes e Microsoft Foundry**. Em 2026 foram aposentadas DP-100, AI-102, AI-900, AZ-204 e AZ-500 — todas com substitutos "AI-first". Quem estuda para certificações antigas precisa migrar o roteiro.

---

## 2. Trilha Azure focada em IA (ênfase — Microsoft Foundry)

> O braço **principal** desta trilha. Foca em **Microsoft Foundry** (hub unificado para construir apps e agentes de IA), **Azure OpenAI**, RAG e agentes.

```mermaid
graph LR
  A[AZ-900<br/>Azure Fundamentals] --> B[AI-901<br/>Azure AI Fundamentals]
  B --> C[AB-620<br/>AI Agent Builder]
  C --> D[AI-103<br/>Azure AI Apps & Agents Developer]
  D --> E[AZ-305 / AB-100<br/>Expert]
```

### Fase 1 — AZ-900: Azure Fundamentals (fundamentos de cloud)
Entrada obrigatória no ecossistema. Ensina conceitos de cloud, serviços principais do Azure, governança, RBAC/Entra ID, custo — **base cobrada em todas as provas seguintes**.

### Fase 2 — AI-901: Azure AI Fundamentals (fundamentos de IA)
Nova versão da AI-900 (aposentada em 30/06/2026). Cobre conceitos de IA/ML, **Microsoft Foundry**, IA generativa, agentes, princípios de **responsible AI** e serviços de linguagem/visão/fala/OCR. Nenhuma programação exigida.

### Fase 3 — Exames de IA generativa e agentes
Aqui os antigos **AI-050** ("Develop Generative AI Solutions with Azure OpenAI") e **AI-051** foram **superados**: o conteúdo da AI-050 virou o Applied Skill **APL-2011**, aposentado em 15/04/2026, e o Applied Skill "Create an AI agent" foi aposentado em 28/05/2026. O caminho atual para agentes é:

- **AB-620 — AI Agent Builder Associate** (GA em junho/2026): construção de agentes enterprise no **Microsoft Copilot Studio** (tópicos, ferramentas, RAG, MCP, protocolo A2A, Power Fx, Dataverse). É o "AI-051 moderno".
- Alternativa gratuita e hands-on: **Applied Skills** atuais de agentes/Fabric no Microsoft Learn.

### Fase 4 — AI-103: Azure AI Apps and Agents Developer Associate (especialização)
Substituta da **AI-102** (aposentada em 30/06/2026). É o exame "queridinho" de 2026: desenvolvimento de **aplicações generativas e agentes em Microsoft Foundry** com Python — deployment de modelos, **RAG**, agentes com multi-step reasoning e multi-agent orchestration, avaliação e monitoramento, custos. *A ex-Azure AI Engineer caminha para cá.*

> **Se você veio da DP-100 / quer MLOps:** o destino natural é a **AI-300 (MLOps Engineer Associate)**, substituta oficial da DP-100 (aposentada em 01/06/2026) — MLOps + GenAIOps: pipelines, IaC (Bicep), CI/CD, drift, observabilidade e governança de modelos.

---

## 3. Trilha Azure focada em dados (braço alternativo)

> Braço voltado a dados. A **data foundation alimenta a IA** (RAG, fine-tuning, semântica) — ver "ponto de junção" na seção 5.

```mermaid
graph LR
  A[DP-900<br/>Azure Data Fundamentals] --> B[DP-700<br/>Fabric Data Engineer]
  A --> C[DP-600<br/>Fabric Analytics Engineer]
  A --> D[DP-300<br/>Azure Database Administrator]
```

### Fase 1 — DP-900: Azure Data Fundamentals
Conceitos de dados relacionais/não relacionais, workloads transacionais vs. analíticos, Azure SQL, Cosmos DB, armazenamento, **Microsoft Fabric**, Databricks e Power BI. Sem programação.

### Fase 2 (engenharia) — DP-700: Fabric Data Engineer Associate
Substituta da **DP-203** (aposentada em 31/03/2025). Provas 100% em **Microsoft Fabric**: lakehouse, warehouse, OneLake, pipelines, Dataflow Gen2, notebooks (Spark/PySpark), **SQL analytics**, **Real-Time Intelligence**, KQL, governança. É o exame de engenheiro de dados vigente.

### Fase 2 (analytics) — DP-600: Fabric Analytics Engineer Associate
Transformação de dados com Fabric, modelagem **semântica** (star schema, DAX), **Direct Lake**, Power BI + Fabric, versionamento de modelos e monitoramento de soluções analíticas.

### Fase 3 (banco de dados) — DP-300: Azure Database Administrator Associate
Administração de **Azure SQL** e SQL Server (híbrido): deploy de recursos, alta disponibilidade/DR, backups, segurança de dados, tuning de performance, monitoramento. **Permanece ativa** — base para quem precisa de banco para sustentar apps de IA.

---

## 4. Detalhamento por exame

### 4.1 AZ-900 — Azure Fundamentals
| Campo | Valor |
|---|---|
| Código / nome | AZ-900 · Azure Fundamentals |
| Status | ✅ **Ativo** (guia de estudo atualizado em jul/2026) |
| Nível | Fundamentals |
| Esforço estimado | 15–25 h |
| Pré-requisitos | Nenhum |
| Formato | 40–60 questões, ~85 min, nota 700/1000, ~US$ 99 (voucher grátis via **Virtual Training Days**) |
| Substituição | — (segue no catálogo) |
| Recursos | [Guia oficial AZ-900](https://learn.microsoft.com/en-us/credentials/certifications/azure-fundamentals/) · Trilha "Microsoft Azure Fundamentals: Describe cloud concepts" |
| Simulados | MeasureUp (oficial), testes práticos da Udemy (Scott Duffy), **Microsoft Learn Practice Assessment** |

### 4.2 AI-901 — Azure AI Fundamentals
| Campo | Valor |
|---|---|
| Código / nome | AI-901 · Azure AI Fundamentals |
| Status | ✅ **Ativo** (GA em jun/2026) — substituiu a **AI-900** |
| Nível | Fundamentals |
| Esforço estimado | 20–30 h |
| Pré-requisitos | Nenhum (noção de Python ajuda, não obrigatória) |
| Formato | ~50–60 questões, 60 min, nota 700/1000, ~US$ 99 |
| Substituição | **AI-900 → AI-901** (aposentada em 30/06/2026; mesmo nome de certificação) |
| Recursos | [Guia oficial AI-901](https://learn.microsoft.com/en-us/credentials/certifications/azure-ai-fundamentals/) · curso AI-901T00 · trilhas de Foundry/agentes no Learn |
| Simulados | Practice Assessment oficial, Udemy/Whizlabs "AI-901 Practice Tests", MeasureUp |

### 4.3 AB-620 — AI Agent Builder Associate
| Campo | Valor |
|---|---|
| Código / nome | AB-620 · Designing and Building Integrated AI Agent Solutions in Copilot Studio |
| Status | ✅ **Ativo** (GA jun/2026) |
| Nível | Associate |
| Esforço estimado | 60–80 h |
| Pré-requisitos | Experiência com Copilot Studio/Power Platform; noções de RAG, MCP, A2A e Dataverse |
| Formato | ~120 min, nota 700/1000, ~US$ 165 (aberto — consulta ao Learn permitida durante a prova) |
| Substituição | **Novo** (absorve o espaço de agentes dos antigos AI-050/AI-051 e Applied Skills) |
| Recursos | [Guia oficial AB-620](https://learn.microsoft.com/en-us/credentials/certifications/ai-agent-builder-associate/) · docs do Copilot Studio |
| Simulados | MeasureUp, Udemy, ExamTopics (usar com cautela) |

### 4.4 AI-103 — Azure AI Apps and Agents Developer Associate
| Campo | Valor |
|---|---|
| Código / nome | AI-103 · Developing AI Apps and Agents on Azure |
| Status | ✅ **Ativo** (beta em 21/04/2026, GA em jun/2026) |
| Nível | Associate |
| Esforço estimado | 80–120 h |
| Pré-requisitos | Python, noções de Microsoft Foundry, Azure OpenAI, RAG e agentes |
| Formato | 120 min, nota 700/1000, ~US$ 165 |
| Substituição | **AI-102 → AI-103** (AI-102 aposentada em 30/06/2026) |
| Recursos | [Guia oficial AI-103](https://learn.microsoft.com/en-us/credentials/certifications/azure-ai-apps-and-agents-developer-associate/) · curso AI-103T00 |
| Simulados | MeasureUp, Udemy/Examinotion "AI-103", laboratórios práticos no Foundry |

### 4.5 AI-300 — MLOps Engineer Associate (opcional / caminho de modelo)
| Campo | Valor |
|---|---|
| Código / nome | AI-300 · Operationalizing Machine Learning and Generative AI Solutions |
| Status | ✅ **Ativo** (beta; GA previsto 2026) |
| Nível | Associate |
| Esforço estimado | 80–120 h |
| Pré-requisitos | Experiência em ML/MLOps: IaC (Bicep), CI/CD (GitHub Actions), Azure Machine Learning, Foundry |
| Formato | 120 min, nota 700/1000, ~US$ 165 |
| Substituição | **DP-100 → AI-300** (DP-100 aposentada em 01/06/2026) |
| Recursos | [Guia oficial AI-300](https://learn.microsoft.com/en-us/credentials/certifications/operationalizing-machine-learning-and-generative-ai-solutions/) · curso AI-300T00 |
| Simulados | MeasureUp, Whizlabs, labs de MLOps/GenAIOps |

### 4.6 DP-900 — Azure Data Fundamentals
| Campo | Valor |
|---|---|
| Código / nome | DP-900 · Azure Data Fundamentals |
| Status | ✅ **Ativo** |
| Nível | Fundamentals |
| Esforço estimado | 15–20 h |
| Pré-requisitos | Nenhum |
| Formato | ~40–50 questões, 45 min, nota 700/1000, ~US$ 99 |
| Substituição | — (segue no catálogo) |
| Recursos | [Guia oficial DP-900](https://learn.microsoft.com/en-us/credentials/certifications/azure-data-fundamentals/) · trilha "Describe the concepts of data" |
| Simulados | MeasureUp, Udemy (Scott Duffy), Practice Assessment |

### 4.7 DP-700 — Fabric Data Engineer Associate
| Campo | Valor |
|---|---|
| Código / nome | DP-700 · Designing and Implementing Data Solutions with Microsoft Fabric |
| Status | ✅ **Ativo** |
| Nível | Associate |
| Esforço estimado | 80–100 h |
| Pré-requisitos | Experiência com Fabric/OneLake, SQL, PySpark/Python; recomendado DP-900 (não obrigatório) |
| Formato | 100 min, nota 700/1000, ~US$ 165 |
| Substituição | **DP-203 → DP-700** (DP-203 aposentada em 31/03/2025) |
| Recursos | [Guia oficial DP-700](https://learn.microsoft.com/en-us/credentials/certifications/fabric-data-engineer-associate/) · [Fabric trial grátis](https://learn.microsoft.com/en-us/fabric/get-started/fabric-trial) |
| Simulados | MeasureUp, K21 Academy, Udemy, ExamTopics |

### 4.8 DP-600 — Fabric Analytics Engineer Associate
| Campo | Valor |
|---|---|
| Código / nome | DP-600 · Implementing Analytics Solutions Using Microsoft Fabric |
| Status | ✅ **Ativo** |
| Nível | Associate |
| Esforço estimado | 40–80 h |
| Pré-requisitos | Experiência com Fabric, DAX, modelagem semântica e Power BI |
| Formato | ~120 min, nota 700/1000, ~US$ 165 |
| Substituição | — (novo, ecossistema Fabric) |
| Recursos | [Guia oficial DP-600](https://learn.microsoft.com/en-us/credentials/certifications/fabric-analytics-engineer-associate/) |
| Simulados | MeasureUp, Udemy, The Data Community (artigos + questões) |

### 4.9 DP-300 — Azure Database Administrator Associate
| Campo | Valor |
|---|---|
| Código / nome | DP-300 · Administering Relational Databases on Microsoft Azure |
| Status | ✅ **Ativo** |
| Nível | Associate |
| Esforço estimado | 60–100 h |
| Pré-requisitos | SQL, bancos relacionais; Azure SQL e SQL Server (híbrido) |
| Formato | ~120 min (inclui case studies), nota 700/1000, ~US$ 165 |
| Substituição | — (segue no catálogo) |
| Recursos | [Guia oficial DP-300](https://learn.microsoft.com/en-us/credentials/certifications/azure-database-administrator-associate/) |
| Simulados | MeasureUp, Udemy (Calvin Tong), Practice Assessment |

---

## 5. Ponto de junção dos dois braços

Os dois braços **convergem** — IA sem dados de qualidade não existe. Recomendado:

- **DP-900 (fundamentos de dados)** + **AI-901 (fundamentos de IA)** em paralelo — curto, barato e sem expirar.
- O **Microsoft Fabric** é o ponto de união: fornece o **OneLake** (dados) que alimenta **RAG e agentes** no **Microsoft Foundry** (IA). Dominar Fabric (DP-700) + Foundry (AI-103) cobre o pipeline completo **"dados → modelo → agente"**.
- **Perfil recomendado 2026:** `AZ-900 → AI-901 → DP-900 → AI-103 (+ DP-700 se fizer dados)`.
- Alternativas de consolidação: **AB-100** (Agentic AI Business Solutions Architect, Expert) e **AZ-305** (Solutions Architect) para arquitetura end-to-end.

```mermaid
graph LR
  subgraph IA[Braço IA]
    A1[AZ-900] --> A2[AI-901]
    A2 --> A3[AB-620]
    A3 --> A4[AI-103]
  end
  subgraph DADOS[Braço Dados]
    D1[DP-900] --> D2[DP-700]
    D1 --> D3[DP-600]
    D1 --> D4[DP-300]
  end
  D2 -. "OneLake + dados" .-> A4
  A4 -. "Foundry consome dados" .-> D2
```

---

## 6. Tecnologias-chave que caem na prova

| Tecnologia | Onde cai | O que saber |
|---|---|---|
| **Microsoft Foundry** (ex-Azure AI Studio) | AI-901, AI-103, AI-300, AB-620 | Projetos, hub, model catalog, playground, deployment, agent framework, avaliação |
| **Azure OpenAI** | AI-901, AI-103 | Modelos GPT/o-series, deploy, tokens, temperature/top-p, system prompts, fine-tuning, Assistants/Agents API |
| **Copilot** | AI-901, AB-620, AB-900 | Copilot Studio, copilots da Microsoft 365, orquestração de agentes |
| **RAG** | AI-103, AI-901 | Indexação, chunking, embeddings, **Azure AI Search / AI Foundry index** |
| **Fabric** | DP-700, DP-600, DP-900 | OneLake, lakehouse, warehouse, pipelines, Direct Lake, KQL, Semantic Models |
| **Synapse** | DP-700 (legado), DP-900 | Conceitos históricos; uso atual cai para Fabric (OneLake) |
| **Azure Machine Learning** | AI-300, DP-100 (legado) | Workspace, experimentos, MLflow, endpoints, AutoML |
| **Cosmos DB** | DP-900, DP-300, AI-103 | APIs (SQL, MongoDB), particionamento, RU, vetores (vector store p/ RAG) |
| **Key Vault** | AZ-900, AI-103, AI-300, DP-700 | Armazenar segredos/chaves; nunca embutir credenciais no código |
| **Entra ID (RBAC)** | AZ-900, AI-103, AI-300, DP-700 | Controle de acesso, atribuição de roles, managed identity, Conditional Access |
| **Responsible AI** | AI-901, AI-103, AI-300 | 6 princípios (fairness, reliability, privacy, inclusiveness, transparency, accountability), filtros de conteúdo, evals |

---

## 7. Dicas específicas de prova (Dados & IA no Azure)

**Geral:**
- [ ] **Leia o study guide oficial** de cada exame no Microsoft Learn — é o contrato da prova; domínios e pesos mudaram em 2026.
- [ ] Faça **labs de verdade**: Foundry, Fabric e agentes só caem bem para quem já "construiu" uma vez. Use a **Fabric trial gratuita** e a **conta gratuita do Azure**.
- [ ] Use o **Microsoft Learn Practice Assessment** (grátis e oficial) como termômetro antes de pagar simulados.
- [ ] Fuja de "brain dumps"; use simulados para **aprender o porquê**, não para decorar gabarito.
- [ ] Reserve tempo de **renovação anual** das certificações Associate (avaliação online gratuita).

**Fundamentals (AZ-900, AI-901, DP-900):**
- [ ] São provas de **reconhecimento e cenário**: leia a pergunta e mapeie o *serviço/uso correto* (ex.: qual serviço para sentimento de texto? → Language/Azure AI Language).
- [ ] Decore pouco, **entenda trade-offs**: SQL vs. NoSQL, transacional vs. analítico, IaaS vs. PaaS vs. SaaS.
- [ ] Em AZ-900, domine **modelos de custo** (CapEx/OpEx, TCO vs. pricing calculator) e RBAC vs. Azure Policy vs. locks.
- [ ] Em AI-901, priorize **Foundry + RAG + agentes + responsible AI** — é o novo foco pesado da prova.

**Associate IA (AI-103, AB-620, AI-300):**
- [ ] **Python e SDKs** (openai/azure-ai-inference, azure-ai-agent) — espere trechos de código e escolha de API.
- [ ] Em AI-103: saiba **decidir entre RAG e fine-tuning**, configurar filtros de conteúdo, avaliar apps com datasets e métricas, e **estimar custo** (provisioned vs. pay-as-you-go).
- [ ] Em AB-620: pratique **ferramentas no Copilot Studio** (API/REST, MCP, Power Automate), topics e multi-agent; revise RAG, protocolo A2A e Power Fx.
- [ ] Em AI-300: domine **pipeline de MLOps** (registro de modelo → endpoint → monitoramento), drift detection, IaC e GitHub Actions.
- [ ] Leia alternativas certas/erradas até o fim — provas da Microsoft usam pegadinhas de "melhor resposta" (not all answers are 100% wrong).

**Associate Dados (DP-700, DP-600, DP-300):**
- [ ] **DP-700**: espere **case studies**; saiba quando usar pipeline vs. Dataflow Gen2 vs. notebook, e lakehouse vs. warehouse. KQL (Real-Time Intelligence) cai.
- [ ] **DP-600**: refine **DAX e modelos semânticos**; conheça Direct Lake vs. import vs. live connection e incrementar refresh.
- [ ] **DP-300**: revise **backup/PITR, geo-replication, failover, TDE/Always Encrypted** e monitoramento (DMVs, query store).

---

## Checklist final (resumo executável)

- [ ] **AZ-900** (15–25 h) → base de cloud/RBAC/custo — ativa
- [ ] **AI-901** (20–30 h) → fundamentos de IA/Foundry/agentes — ativa (nova)
- [ ] **DP-900** (15–20 h) → fundamentos de dados/Fabric — ativa
- [ ] **AB-620** (60–80 h) → agentes no Copilot Studio — ativa (nova)
- [ ] **AI-103** (80–120 h) → apps e agentes no Foundry — ativa (nova; ex-AI-102)
- [ ] **AI-300** (80–120 h) → MLOps/GenAIOps — ativa (beta; ex-DP-100)
- [ ] **DP-700** (80–100 h) → engenharia de dados Fabric — ativa (ex-DP-203)
- [ ] **DP-600** (40–80 h) → analytics Fabric — ativa
- [ ] **DP-300** (60–100 h) → DBA Azure SQL — ativa

> **Ordem recomendada para 2026 (perfil IA/dados):** AZ-900 → AI-901 → DP-900 → **AI-103** (núcleo) → AB-620 ou DP-700 conforme a função → consolidar com AZ-305/AB-100.

---

## Benchmarks e Comparações

### 1. Benchmark interno da trilha Azure

| Exame | Código | Esforço (h) | Custo | Dificuldade (1–5) | Validade |
|---|---|---|---|---|---|
| Azure Fundamentals | AZ-900 | 15–25 | ~US$ 99 | 1 | Vitalícia |
| Azure AI Fundamentals | AI-901 | 20–30 | ~US$ 99 | 1 | Vitalícia |
| Azure Data Fundamentals | DP-900 | 15–20 | ~US$ 99 | 1 | Vitalícia |
| AI Agent Builder Associate | AB-620 | 60–80 | ~US$ 165 | 3 | 1 ano |
| Azure AI Apps and Agents Developer | AI-103 | 80–120 | ~US$ 165 | 4 | 1 ano |
| MLOps Engineer | AI-300 | 80–120 | ~US$ 165 | 4 | 1 ano |
| Fabric Data Engineer | DP-700 | 80–100 | ~US$ 165 | 4 | 1 ano |
| Fabric Analytics Engineer | DP-600 | 40–80 | ~US$ 165 | 3 | 1 ano |
| Azure Database Administrator | DP-300 | 60–100 | ~US$ 165 | 3 | 1 ano |

> **Trilha IA completa recomendada (AZ-900 + AI-901 + AI-103):** ~115–175 h e ~US$ 363. Com AB-620 e DP-900, ~190–275 h e ~US$ 627.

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

### 3. Benchmark de mercado IA 2026 (demanda)

Ordem de demanda de profissionais (padrão do time):

1. **IA generativa / agentes** — o topo da demanda (AI-103, AB-620)
2. **Engenharia de dados** — base que sustenta IA (DP-700/Fabric)
3. **ML / MLOps** — consolidação e operação de modelos (AI-300)
4. **Analytics** — BI e semântica (DP-600, Power BI)

### 4. Quando escolher AWS vs. Azure vs. GCP

Critérios de decisão:

- **AWS:** domina startups e cloud-native; a maior base de vagas global e a certificação de IA mais reconhecida (AIF-C01), mas a trilha é a mais longa e cara.
- **Azure:** vence em empresas Microsoft 365/Copilot, órgãos públicos e setor enterprise brasileiro; a mais barata e rápida nos fundamentals.
- **GCP:** melhor para empresas data-heavy e ML profundo (BigQuery, Vertex AI) e o maior salário médio nos EUA, mas as provas Professional são as mais difíceis.
- **Ecossistema do empregador:** escolha pela stack que a empresa já usa — certificar-se na cloud da vaga vale mais do que a "melhor" cloud do mercado.
- **Tempo e orçamento disponível:** Azure é a entrada mais rápida/barata para validar IA; AWS/GCP exigem mais investimento antes do primeiro retorno.

### 5. Ponto de vista Azure — onde vence e onde perde

**Onde a trilha Azure vence:**

- **Mais barata e rápida nos fundamentals:** 3 certificações (AZ-900, AI-901, DP-900) por ~US$ 297 e ~50–75 h, todas **vitalícias** — contraste com AWS/GCP, cujos fundamentals expiram.
- **Integração total com Microsoft 365/Copilot/enterprise:** Copilot Studio, Foundry e Fabric conversam nativamente com a stack da Microsoft — decisão natural para empresas já no ecossistema.
- **AB-620 com consulta ao Learn:** o exame de agentes permite abrir o Microsoft Learn durante a prova, reduzindo a pressão de decoreba.
- **Pilar de dados = Microsoft Fabric:** a trilha é coesa em torno de OneLake → Foundry, cobrindo "dados → modelo → agente" com menos exames.

**Onde a trilha Azure perde:**

- **Associate expira em 1 ano:** AI-103, AI-300, DP-700, DP-600 e DP-300 exigem renovação anual gratuita online — um custo de manutenção contínuo que AWS/GCP não têm (3 anos).
- **Menos reconhecimento global que AWS:** no mercado internacional e em vagas fora do ecossistema Microsoft, o AWS AI Practitioner ainda tem mais peso como porta de entrada.
- **GCP paga mais em ML puro:** para posições deep ML/data science, GCP tende a ter salários mais altos (topo ~US$ 170–220k nos EUA).

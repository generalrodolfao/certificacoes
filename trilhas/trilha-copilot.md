# Trilha de Certificações Microsoft Copilot — Dados & Inteligência Artificial

> **Atualizado em julho/2026** — catálogo verificado no Microsoft Learn, Skills Hub Blog e portfólio de credenciais 2026.
> ⚠️ **Correções importantes em relação ao que circula na internet:** **MS-4001** ("Build collaborative apps for Microsoft Teams"), **MS-4002** ("Prepare security and compliance to support Microsoft 365 Copilot") e **MS-4004** ("Empower your workforce with Microsoft 365 Copilot Use Cases") são **cursos**, não exames. **Não existe** certificação "Microsoft 365 Certified: Copilot User" nem "Copilot Advanced". A certificação Copilot da Microsoft vive no portfólio **AB-xxx**: a fundamentals é a **AB-900** (que substituiu a MS-900, aposentada em 31/03/2026) e a de agentes é a **AB-620**. Os Applied Skills de agentes ("Create custom agents with Microsoft Copilot Studio", APL-7008) foram **aposentados em 30/06/2026** — o caminho oficial para agentes agora é a AB-620. Não há exame gratuito permanente: os fundamentals custam ~US$ 99 e os Associate ~US$ 165, com vouchers gratuitos apenas em eventos promocionais.

---

## 1. Visão geral do ecossistema Copilot (Microsoft, role-based)

A certificação Copilot não é uma trilha única — é o braço do portfólio Microsoft voltado a **produtividade com IA, agentes e Microsoft 365**. Três camadas:

| Nível | Descrição | Validade | Exemplos |
|---|---|---|---|
| **Fundamentals** | Alfabetização em IA/Copilot no contexto do Microsoft 365, sem exigir programação. Uma prova, conceitual. | **Não expiram** (vitalícias) | AB-900, AI-901, PL-900 |
| **Associate** | Papel técnico operacional (construtor de agentes, desenvolvedor de apps de IA, builder Power Platform). Uma prova por função. | Expira em 1 ano; renovação gratuita online | AB-620, AI-103, AB-410 |
| **Expert / negócios** | Arquitetura e liderança em IA agentica (Agentic AI Architect) e uso de IA sem código (AI Business Professional, AI Transformation Leader). | Expira em 1 ano; renovação gratuita | AB-100, AB-730, AB-731 |

**Tendência de mercado (2026):** a Microsoft consolidou todo o portfólio "Copilot" no prefixo **AB** (AI Business). Em 2026 foram lançadas 4 certificações novas de IA (AB-900, AB-100, AB-730, AB-731) e o foco migrou de "usar o Copilot" (treinamento gratuito) para **"construir e administrar agentes"** (AB-620). Os Applied Skills de agentes saíram do catálogo em 30/06/2026 para dar espaço às certificações. Quem estuda MS-4001/MS-4002 achando que vai "fazer prova de Copilot" precisa entender: **esses códigos são cursos**, sem exame vinculado.

---

## 2. Trilha Copilot (fases de estudo)

> A trilha é construída em 4 fases. As fases 0–2 são majoritariamente **GRATUITAS**; o dinheiro começa a entrar na fase 3 (agentes).

```mermaid
graph LR
  B[Fase 0: Badges gratuitos<br/>Microsoft Learn / Applied Skills] --> A[Fase 1: AB-900<br/>Copilot & Agent Administration Fundamentals]
  A --> C[Fase 3: AB-620<br/>AI Agent Builder Associate]
  A --> D[Fase 3b: AI-103<br/>Azure AI Apps & Agents Developer]
  C --> E[Fase 4: AB-100<br/>Agentic AI Business Solutions Architect]
  D --> E
  A -. "Fase 2 (sem exame)" .-> F[AB-410<br/>Intelligent Applications Builder]
```

### Fase 0 — Badges gratuitos e Applied Skills (GRATUITO)
Sem prova paga. Os **learning paths** do Microsoft Learn concedem **badges** no perfil e cobrem exatamente o que as certificações vão avaliar. Em paralelo, os **Applied Skills** são avaliações práticas em laboratório (~45 min, sem custo de exame) que validam cenários específicos:

- Learning paths: *Get started with Microsoft 365 Copilot*, *Empower your workforce with Copilot Use Cases*, *Prepare your organization for Microsoft 365 Copilot*, *Prepare security and compliance to support Microsoft 365 Copilot*.
- Applied Skills (2026): *Enhance agents with autonomous capabilities* (Copilot Studio), *Create an AI agent*, *Streamline business workflows with AI chat*, *Generate reports with AI research agents*, *Build a generative AI chat app*.
- ⚠️ O Applied Skill *Create custom agents with Microsoft Copilot Studio* foi **aposentado em 30/06/2026** — não estude para ele, vá direto à AB-620.

### Fase 1 — AB-900: Copilot and Agent Administration Fundamentals (BARATO, < US$ 100; ESSENCIAL)
**A única fundamentals de Copilot que existe.** Substituiu a MS-900 (aposentada em 31/03/2026). Voltada a **administradores** do Microsoft 365: configuração, segurança e governança de Copilot e de agentes. 45 min, nota 700/1000, **vitalícia**. Se você vive de Microsoft 365, é o seu ponto de partida — e a base conceitual cobrada nas provas de agente.

### Fase 2 — Copilot User/Use Cases e Copilot Advanced/Design (NÃO HÁ EXAME)
**Não existe prova de "Copilot User" nem de "Copilot Advanced".** O que existe é treinamento **gratuito** (learning paths e cursos MS-4001/MS-4002/MS-4004) que prepara para os Applied Skills e para as certificações de verdade. Para quem quer **Design/Architecture** sem código, o destino é a **AB-410** (Intelligent Applications Builder, Power Platform) ou a **AB-100** (Agentic AI Architect, Expert). Para segurança/compliance do Copilot, o caminho é o **MS-4002** (curso) + o Applied Skill correspondente — não um exame.

### Fase 3 — Agentes: AB-620 (Copilot Studio) + AI-103 (Azure/Foundry) (ESSENCIAL)
O núcleo da demanda de 2026:

- **AB-620 — AI Agent Builder Associate** (GA jun/2026): construir e integrar agentes enterprise no **Microsoft Copilot Studio** — tópicos, ferramentas (API, MCP, Power Automate, conectores), RAG, protocolo A2A, Power Fx, Dataverse, agentes multi-agente. É o exame de "builder de agentes".
- **AI-103 — Azure AI Apps and Agents Developer Associate** (GA jun/2026): desenvolvimento de apps e agentes generativos no **Microsoft Foundry** com Python — RAG, orquestração multi-agente, avaliação, custo, segurança. É o exame do "engenheiro de IA", par natural da AB-620.

### Fase 4 — Consolidação: AB-100 (Expert)
**AB-100 — Agentic AI Business Solutions Architect** (Expert, GA fev/2026): arquitetura e governança de soluções de IA agentica multi-agente integrando Copilot, Foundry Tools e Dynamics 365. Recomendado só depois da AB-620/AI-103, para quem atua em arquitetura.

---

## 3. Portfólio Copilot ampliado (Power Platform e negócios)

- **AB-410 — Intelligent Applications Builder Associate** (GA jun/2026): apps com Copilot e agentes no Power Platform (Dataverse, Power Apps, Power Automate, Power Pages, AI Hub, Power Fx). Substitui a **PL-200** (aposentada em 31/08/2026). Para quem constrói soluções low-code com IA.
- **AB-730 — AI Business Professional** (GA fev/2026): uso de IA generativa e Copilot em fluxos de negócio **sem código**.
- **AB-731 — AI Transformation Leader** (GA fev/2026): definição de valor de negócio da IA e adoção corporativa.
- **SC-5006** ("Enhance security operations by using Microsoft Security Copilot") é **curso/learning path**, sem exame — para especialização em Security Copilot, siga o portfólio SC-xxx.

---

## 4. Detalhamento por exame

### 4.1 AB-900 — Copilot and Agent Administration Fundamentals
| Campo | Valor |
|---|---|
| Código / nome | AB-900 · Microsoft 365 Copilot and Agent Administration Fundamentals |
| Status | ✅ **Ativo** (GA fev/2026) — **substituiu a MS-900** |
| Nível | Fundamentals |
| Esforço estimado | 15–20 h |
| Pré-requisitos | Nenhum; familiaridade com Microsoft 365 e admin centers ajuda |
| Formato | 45 min, 40–60 questões, nota 700/1000, ~US$ 99 |
| Validade | **Vitalícia** (fundamentals) |
| Substituição | **MS-900 → AB-900** (aposentada em 31/03/2026) |
| Recursos | [Guia oficial AB-900](https://learn.microsoft.com/en-us/credentials/certifications/copilot-and-agent-administration-fundamentals/) · [Estudo AB-900](https://aka.ms/ab900-StudyGuide) · curso AB-900T00 · learning paths *Explore M365 administration* e *Explore M365 Copilot and agent administration* |
| Simulados | Practice Assessment oficial (gratuito), MeasureUp, Udemy "AB-900", Whizlabs |

> Conteúdo: core features e objetos do M365 (30–35%), proteção e governança de dados com **Microsoft Purview** (o maior peso — ~35–40%), e tarefas administrativas de **Copilot e agentes** (licenciamento, monitoramento, aprovação e governança de agentes).

### 4.2 AB-620 — AI Agent Builder Associate
| Campo | Valor |
|---|---|
| Código / nome | AB-620 · Designing and Building Integrated AI Agent Solutions in Copilot Studio |
| Status | ✅ **Ativo** (beta abr/2026, GA jun/2026) |
| Nível | Associate |
| Esforço estimado | 60–80 h |
| Pré-requisitos | Experiência com Copilot Studio/Power Platform; noções de RAG, MCP, A2A e Dataverse |
| Formato | ~120 min, nota 700/1000, ~US$ 165 (consulta ao Microsoft Learn permitida durante a prova) |
| Validade | 1 ano (renovação gratuita online) |
| Substituição | **Novo** — absorve o espaço dos Applied Skills de agentes (APL-7008, aposentado em 30/06/2026) |
| Recursos | [Guia oficial AB-620](https://learn.microsoft.com/en-us/credentials/certifications/ai-agent-builder-associate/) · [Study guide AB-620](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-620) · docs do Copilot Studio |
| Simulados | MeasureUp, Udemy "AB-620", ExamTopics (usar com cautela) |

> Domínios: Plan and configure agent solutions (30–35%), Integrate and extend agents in Copilot Studio (40–45%), Test and manage agents (20–25%). É o exame de **maior demanda** do portfólio Copilot em 2026.

### 4.3 AI-103 — Azure AI Apps and Agents Developer Associate
| Campo | Valor |
|---|---|
| Código / nome | AI-103 · Developing AI Apps and Agents on Azure |
| Status | ✅ **Ativo** (beta abr/2026, GA jun/2026) |
| Nível | Associate |
| Esforço estimado | 80–120 h |
| Pré-requisitos | Python, noções de Microsoft Foundry, Azure OpenAI, RAG e agentes |
| Formato | 120 min, 40–60 questões (case studies), nota 700/1000, ~US$ 165 |
| Validade | 1 ano (renovação gratuita online) |
| Substituição | **AI-102 → AI-103** (AI-102 aposentada em 30/06/2026) |
| Recursos | [Guia oficial AI-103](https://learn.microsoft.com/en-us/credentials/certifications/azure-ai-apps-and-agents-developer-associate/) · curso AI-103T00 |
| Simulados | MeasureUp, Udemy "AI-103", laboratórios no Foundry |

> Domínio maior: *Implement generative AI and agentic solutions* (30–35%). É a evolução da ex-Azure AI Engineer e o par de "dev" da AB-620.

### 4.4 AB-410 — Intelligent Applications Builder Associate (opcional, Power Platform)
| Campo | Valor |
|---|---|
| Código / nome | AB-410 · Building Intelligent Applications |
| Status | ✅ **Ativo** (beta abr/2026, GA jun/2026) |
| Nível | Associate |
| Esforço estimado | 40–60 h |
| Pré-requisitos | Copilot no Power Platform, Copilot Studio, Dataverse, Power Fx, low-code |
| Formato | ~120 min, nota 700/1000, ~US$ 165 |
| Validade | 1 ano (renovação gratuita online) |
| Substituição | **PL-200 → AB-410** (PL-200 aposentada em 31/08/2026) |
| Recursos | [Guia oficial AB-410](https://learn.microsoft.com/en-us/credentials/certifications/intelligent-applications-builder-associate/) · [Study guide AB-410](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-410) |
| Simulados | MeasureUp, Udemy "AB-410", PassQuestion |

### 4.5 AB-100 — Agentic AI Business Solutions Architect (opcional, Expert)
| Campo | Valor |
|---|---|
| Código / nome | AB-100 · Agentic AI Business Solutions Architect |
| Status | ✅ **Ativo** (GA fev/2026) |
| Nível | Expert |
| Esforço estimado | 80–120 h |
| Pré-requisitos | Certificação Associate em Power Platform/Dynamics/IA; experiência em arquitetura multi-agente |
| Formato | ~120 min, nota 700/1000, ~US$ 165 |
| Validade | 1 ano (renovação gratuita online) |
| Substituição | **Novo** (Expert em IA agentica) |
| Recursos | [Exame AB-100](https://learn.microsoft.com/en-us/credentials/certifications/exams/ab-100/) |
| Simulados | MeasureUp, Udemy "AB-100", GitHub timothywarner-org/ab100 |

### 4.6 Badges gratuitos e Applied Skills (não são certificações)
| Campo | Valor |
|---|---|
| Código / nome | Learning paths M365 Copilot + Applied Skills (ex.: *Enhance agents with autonomous capabilities*, *Create an AI agent*) |
| Status | ✅ **Ativos** (Applied Skills de agentes antigos aposentados em 30/06/2026) |
| Nível | Badge / skill |
| Esforço estimado | 5–10 h (learning paths); ~45 min–2 h (Applied Skill com lab) |
| Pré-requisitos | Nenhum |
| Formato | Sem prova; badge no perfil / avaliação prática em laboratório |
| Custo | **GRATUITO** (sem custo de exame; labs que usam Azure podem consumir créditos) |
| Validade | Não expiram |
| Recursos | [Get started with Microsoft 365 Copilot](https://learn.microsoft.com/training/paths/get-started-microsoft-copilot/) · [Copilot Use Cases](https://learn.microsoft.com/training/paths/empower-workforce-copilot-use-cases/) · [Roundup de credenciais fev/2026](https://techcommunity.microsoft.com/blog/skills-hub-blog/microsoft-credentials-roundup-february-2026-edition/3666867) |

> **MS-4001, MS-4002, MS-4004 (cursos, sem exame):** os códigos "MS-400x" são apenas cursos de treinamento. O MS-4002 tem um **Applied Skill** correspondente ("Prepare security and compliance to support Microsoft 365 Copilot") — prática de laboratório, não exame de certificação. Não existe "certificação MS-4001" nem "MS-4002".

---

## 5. Ponto de junção com a trilha Azure/IA

A trilha Copilot **não concorre** com a trilha Azure — ela é o braço *enterprise/Microsoft 365* da mesma estratégia de IA:

- **AB-900 (fundamentos Copilot)** conversa com **AI-901 (Azure AI Fundamentals)** e **PL-900 (Power Platform Fundamentals)**: faça as duas em paralelo para cobrir "Copilot + Azure + Power Platform" por ~US$ 297, todas **vitalícias**.
- **AB-620 (agentes no Copilot Studio)** e **AI-103 (agentes no Foundry)** formam o par "low-code + código" da construção de agentes — o perfil completo de 2026 é **AB-620 + AI-103**.
- O **AB-100 (Expert)** é o destino de arquitetura; a **AB-410** cobre o braço Power Platform.
- Para dados: a **trilha Azure/Databricks** (DP-900/DP-700/Fabric, Lakehouse) alimenta os agentes (RAG) construídos no Copilot Studio/Foundry.

```mermaid
graph LR
  subgraph CO[Braço Copilot]
    A1[Badges gratuitos] --> A2[AB-900]
    A2 --> A3[AB-620]
    A2 --> A4[AB-410]
    A3 --> A5[AB-100]
  end
  subgraph AZ[Braço Azure IA]
    B1[AI-901] --> B2[AI-103]
  end
  A3 -. "agentes low-code + código" .-> B2
  A5 -. "arquitetura" .-> B2
```

---

## 6. Tecnologias-chave que caem na prova

| Tecnologia | Onde cai | O que saber |
|---|---|---|
| **Microsoft 365 Copilot** (Word, Excel, PowerPoint, Outlook, Teams) | AB-900, badges, AB-730 | Use cases, grounding via Microsoft Graph, limitação por permissões do usuário |
| **Microsoft Graph** | AB-900, AB-620 | Acesso a dados do tenant respeitando permissões existentes (SharePoint, OneDrive, Exchange) |
| **Microsoft Purview** | AB-900, MS-4002 (curso) | Sensitivity labels, DLP, eDiscovery, data classification, prevenção de oversharing |
| **Copilot Studio** | AB-620, AB-410, AB-100 | Tópicos, ferramentas (API, MCP, Power Automate), generative answers, RAG, agentes multi-agente |
| **Agentes** (declarativos vs. custom engine) | AB-620, AI-103, AB-100 | Orquestração, A2A, MCP, human-in-the-loop, governança de agentes |
| **RAG / Dataverse** | AB-620, AI-103 | Fontes de conhecimento, índice de busca, chaves de contexto, dados como conhecimento |
| **Power Fx / Dataverse** | AB-620, AB-410 | Fórmulas, tabelas, segurança e modelagem de dados |
| **Microsoft Foundry** | AI-103, AB-100 | Hub de IA, deployment de modelos, avaliação, monitoramento |
| **Entra ID (identidade/acesso)** | AB-900 | Conditional Access, MFA, SSO, atribuição de licenças Copilot |
| **Responsible AI** | AB-900, AB-620, AI-103 | Limites de conteúdo, privacidade dos prompts (não treinam modelos), transparência |

---

## 7. Dicas específicas de prova (Copilot)

**Geral:**
- [ ] **Leia o study guide oficial** de cada exame no Microsoft Learn — AB-900 e AB-620 são exames novos (2026) e o conteúdo muda rápido; o study guide é o contrato da prova.
- [ ] Use o **Practice Assessment oficial** (gratuito) como termômetro antes de pagar simulados.
- [ ] **Pratique no tenant real**: crie um agente no Copilot Studio, atribua licenças no admin center, monte labels no Purview. Exame de Copilot sem prática = reprovação.
- [ ] Faça os **learning paths gratuitos** primeiro (fase 0) — cobrem ~70% do conteúdo da AB-900.
- [ ] Fuja de "brain dumps"; AB-620 permite **consultar o Microsoft Learn durante a prova**, então a decoreba vale menos que saber *o que procurar*.
- [ ] Reserve tempo de **renovação anual** das certificações Associate (avaliação online gratuita no Learn).

**AB-900 (fundamentals):**
- [ ] Pese o **Microsoft Purview** (~35–40% da prova): sensitivity labels, DLP, eDiscovery, e o impacto da proteção de dados no Copilot.
- [ ] Domine os **admin centers**: M365 Admin Center, Entra, Purview, SharePoint, Power Platform — saber onde cada tarefa é feita.
- [ ] Entenda **governança de agentes**: onde se aprova/publica/monitora um agente (admin centers) e como o licenciamento Copilot funciona (incluindo Researcher/Analyst).

**AB-620 (agentes):**
- [ ] Pratique **ferramentas no Copilot Studio**: conectores, Power Automate, APIs, **MCP**, e integração com fontes de conhecimento (RAG, Dataverse, ServiceNow/SAP).
- [ ] Revise **tópicos vs. generative answers** e quando usar **Power Fx**; espere cenários de *melhor resposta* entre opções parcialmente corretas.
- [ ] Saiba o ciclo de vida do agente: criação → teste → publicação → **monitoramento e avaliação** (analytics, CSAT, deflexão).
- [ ] Conheça agentes **declarativos vs. custom engine** e o protocolo **A2A** (agente para agente).

**AI-103 (dev):**
- [ ] Python e SDKs (azure-ai-inference, azure-ai-agent); espere trechos de código e escolha de API.
- [ ] Saiba **decidir entre RAG e fine-tuning**, configurar filtros de conteúdo, avaliar apps e estimar custo (provisioned vs. pay-as-you-go).

---

## Checklist final (resumo executável)

- [ ] **Badges/learning paths gratuitos** (5–10 h, US$ 0) → base de uso do Copilot — **GRATUITO**
- [ ] **AB-900** (15–20 h, ~US$ 99) → fundamentos Copilot/admin — **BARATO, ESSENCIAL, vitalícia**
- [ ] **AB-620** (60–80 h, ~US$ 165) → agentes no Copilot Studio — **ESSENCIAL (maior demanda)**
- [ ] **AI-103** (80–120 h, ~US$ 165) → apps/agentes no Foundry — par de dev da AB-620
- [ ] **AB-410** (40–60 h, ~US$ 165) → apps inteligentes Power Platform — opcional
- [ ] **AB-100** (80–120 h, ~US$ 165) → arquitetura agentica — opcional (Expert)
- [ ] **AB-730/AB-731** → profissionais de negócio sem código — opcional

> **Ordem recomendada para 2026 (perfil IA/agentes):** badges gratuitos → **AB-900** → **AB-620** (núcleo) → **AI-103** → AB-410 ou AB-100 conforme a função.
> ⚠️ Não perca tempo com MS-4001/MS-4002 como se fossem exames — são cursos. Se o objetivo é prova, estude para as AB-xxx.

---

## Benchmarks e Comparações

### 1. Benchmark interno da trilha Copilot

| Credencial | Código | Esforço (h) | Custo | Dificuldade (1–5) | Validade |
|---|---|---|---|---|---|
| Badges / learning paths gratuitos | — | 5–10 | **US$ 0** | 0 | Vitalícia |
| Applied Skills (labs) | — | 2–6 | US$ 0 (lab) | 2 | 1 ano |
| Copilot & Agent Admin Fundamentals | AB-900 | 15–20 | ~US$ 99 | 1 | **Vitalícia** |
| AI Agent Builder Associate | AB-620 | 60–80 | ~US$ 165 | 3 | 1 ano |
| Azure AI Apps and Agents Developer | AI-103 | 80–120 | ~US$ 165 | 4 | 1 ano |
| Intelligent Applications Builder | AB-410 | 40–60 | ~US$ 165 | 3 | 1 ano |
| Agentic AI Business Solutions Architect | AB-100 | 80–120 | ~US$ 165 | 4 | 1 ano |

> **Trilha Copilot recomendada (badges + AB-900 + AB-620):** ~80–110 h e ~US$ 264. **Completa (com AI-103):** ~160–230 h e ~US$ 429. Faixa geral da trilha: **~40–120 h, ~US$ 99–495** (de AB-900 isolada até a combinação AB-900 + AB-620 + AI-103 + AB-410/AB-100).

### 2. Comparação com o padrão do time (IA 2026)

| Métrica | AWS | Azure | GCP | Databricks | **Copilot (Microsoft 365)** |
|---|---|---|---|---|---|
| 1ª credencial de IA | AIF-C01 (50-70h) | AI-901 (20-30h) | Generative AI Leader (10-20h) | LHF + GenAI Fundamentals (gratuito, 10-20h) | **Badges gratuitos + AB-900 (15-20h)** |
| Custo trilha IA completa | ~US$ 400-650 | ~US$ 363-528 | ~US$ 398-523 | ~US$ 200-400 | **~US$ 99-495** |
| Esforço trilha IA completa | ~410-530h | ~175-255h | ~105-165h | ~150-250h | **~40-120h** |
| Dificuldade das provas | Média-alta | Média | Alta (Professional) | Média (provas curtas) | **Baixa-média** (fundamentals 45 min; AB-620 com consulta ao Learn) |
| Reconhecimento de mercado | Muito alto | Alto (enterprise/Microsoft) | Alto (data/ML) | Alto no nicho lakehouse | **Alto no enterprise Microsoft 365; fora dele, restrito** |
| Renovação | 3 anos | Fundamentals vitalícia; Associate 1 ano | 3 anos (renewal exam) | 2 anos (refazer) | **Fundamentals vitalícia; Associate 1 ano (gratuita online)** |
| Salário médio EUA (2026) | Alto | Alto | Topo (~US$ 170-220k) | Alto em empresas data-heavy | Alto no enterprise brasileiro; mediano em tech pura |
| Melhor para | Startups, cloud-native, mercado amplo | Enterprise, Microsoft 365, órgãos públicos | Empresas data-heavy, ML profundo | Lakehouse/Unity Catalog, dados+GenAI | **Quem vive no Microsoft 365/Copilot, admins e builders de agentes enterprise** |

### 3. Benchmark de mercado IA 2026 (demanda)

IA generativa/agentes > engenharia de dados > ML/MLOps > analytics

**Posicionamento Copilot:** **forte no topo da demanda** — IA generativa e agentes (AB-620 é o exame de agente mais procurado do ecossistema Microsoft, ao lado do AI-103). É **neutra** em engenharia de dados e analytics (isso fica com Azure Fabric/Databricks/Power BI) e **irrelevante** para ML/MLOps. O diferencial: enquanto as outras trilhas entregam o *engenheiro de IA genérica*, a trilha Copilot entrega o *especialista em IA no Microsoft 365* — exatamente o que a empresa enterprise brasileira contrata hoje (rollout de Copilot, agentes de atendimento, automação com Copilot Studio).

### 4. Quando escolher trilha Copilot vs. as demais (matriz perfil → recomendação)

| Perfil | Recomendação |
|---|---|
| Já vive no Microsoft 365/Copilot (Office, Teams, Outlook no dia a dia) | **Copilot primeiro** (badges → AB-900 → AB-620) — valida a ferramenta que a vaga enterprise usa |
| Admin/IT do Microsoft 365 implementando Copilot na empresa | **AB-900** (vitalícia, ~US$ 99) → depois MS-102/SC-xxx conforme a função |
| Builder low-code / Power Platform com IA | **AB-410** (ou AB-620 se o foco for agentes) |
| Desenvolvedor de agentes sem vínculo com Microsoft 365 | **AI-103** (Foundry/Azure) — se a empresa é enterprise M365, combine com AB-620 |
| Entrando no mercado, busca currículo amplo | **AWS primeiro** (hyperscaler tem mais alcance global); Copilot depois como diferenciação enterprise |
| Engenheiro de dados / lakehouse | **Databricks ou Azure Fabric** — Copilot não cobre dados |
| ML/MLOps clássico | **AI-300/AWS/GCP** — fora do escopo Copilot |
| Profissional de negócios sem código | **AB-730/AB-731** (IA para negócios, GA fev/2026) |
| Recurso mais escasso é tempo/custo | **Copilot** — ~40–120h e ~US$ 99–495; é a trilha de IA mais curta e barata do time |

### 5. Ponto de vista Copilot — onde vence e onde perde

**Onde a trilha Copilot vence:**

- **A mais barata e rápida do portfólio de IA:** badges gratuitos + AB-900 (~US$ 99, vitalícia) entregam credencial de IA em ~15–20 h — nada no mercado é mais rápido/barato para entrar em IA agentica.
- **Fundamentals com renovação vitalícia:** AB-900 não expira, ao contrário dos Associate (1 ano) e das certificações AWS/GCP (3 anos).
- **Integração nativa com Microsoft 365/enterprise:** Word, Excel, Outlook, Teams, SharePoint, Purview e Copilot Studio conversam entre si — o Copilot é onde a Microsoft 365 realmente vive. Para a empresa enterprise brasileira (grande adotadora de Microsoft 365), é a certificação que o recrutador local entende na hora.
- **AB-620 com consulta ao Microsoft Learn durante a prova:** menor pressão de decoreba, exame mais justo para quem sabe *raciocinar* em agentes.
- **Demanda 2026 no topo:** agentes (AB-620) é o topo da demanda de IA — e a Microsoft está empurrando todo o catálogo para cá.

**Onde a trilha Copilot perde:**

- **Ecossistema restrito à Microsoft:** se a empresa não usa Microsoft 365/Copilot, a certificação vale pouco — não é uma cert "de nuvem" nem "de dados".
- **Menos prestígio para quem não é enterprise:** no mercado de tech pura (startups, cloud-native), AWS/AI-103/Foundry têm mais peso como porta de entrada.
- **Portfólio confuso e em migração:** MS-4001/MS-4002 como "exames" é mito; Applied Skills de agentes aposentados em jun/2026; AB-620/AI-103/AB-410 só saíram da beta em jun/2026 — material de estudo de terceiros ainda é imaturo.
- **Associate expira em 1 ano** (renovação gratuita, mas é um custo de manutenção que AWS/GCP não têm no mesmo formato — AWS/GCP renovam a cada 3 anos).
- **Não cobre dados nem ML/MLOps:** quem precisa de engenharia de dados ou modelagem precisa complementar com Azure Fabric/Databricks — a trilha Copilot sozinha não sustenta um perfil completo de Dados & IA.

---

*Fontes: Microsoft Learn (páginas das certificações AB-900, AB-620, AI-103, AB-410, AB-100; study guides), Skills Hub Blog (roundup fev/2026 e anúncios AB-620/AI-103), Tech Community (Pearson VUE updates mai/2026), AISkills Navigator. Verifique sempre o status vigente no Learn antes de agendar — o portfólio Copilot ainda está em transição ativa em 2026.*

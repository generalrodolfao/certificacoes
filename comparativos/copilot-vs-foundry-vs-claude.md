# Copilot Studio vs Microsoft Foundry vs Anthropic Claude — para construção de agentes (2026)

**Comparativo para quem vai CONSTRUIR agentes de IA**  
Julho 2026

> Foco: decisão de stack para agentes enterprise. As certificações associadas são
> **AB-620** (Copilot Studio), **AI-103** (Foundry/Azure) e o ecossistema **Anthropic**
> (Academy + Claude, sem exame proctorado obrigatório).

---

## 1. Visão Geral

| Dimensão | Microsoft Copilot Studio | Microsoft Foundry (Azure) | Anthropic Claude |
|----------|--------------------------|---------------------------|------------------|
| **Tipo** | Plataforma low-code de agentes/copilotos | Plataforma cloud de IA (PaaS, code-first) | Modelo + API + SDK (Agent SDK, MCP) |
| **Público** | Citizen developers, analistas de negócio, builders | Engenheiros/desenvolvedores Python | Desenvolvedores de agentes/LLM |
| **Paradigma** | Visual (tópicos, ações, Power Fx) | Código (Python/TS) + portal | Código (Python/TS) + CLI (Claude Code) |
| **Modelos** | Microsoft + OpenAI (GPT via Azure) | 1.900+ (OpenAI, Anthropic, Meta, Phi, etc.) | Apenas Claude (Sonnet/Haiku/Opus) |
| **Integração M365** | ✅ **Nativa** (Teams, SharePoint, Outlook, Graph) | ⚠️ Via API/conectores | ❌ Manual (via Graph API/MCP) |
| **Código necessário** | Mínimo (no-code + Power Fx) | Substantial (Python) | Substantial (Python/TS) |
| **Certificação associada** | **AB-620** (AI Agent Builder Associate) | **AI-103** (Azure AI Apps and Agents) | Anthropic Academy (gratuita, sem prova) |
| **Custo da certificação** | ~US$ 165 | ~US$ 165 | US$ 0 (Academy) |

---

## 2. Plataforma e ecossistema

| Aspecto | Copilot Studio | Microsoft Foundry | Anthropic Claude |
|---------|----------------|-------------------|------------------|
| **Ferramenta principal** | Portal visual (agent builder) | Portal (ai.azure.com) + SDK `azure-ai-projects` | Agent SDK (Python/TS) + Claude Code CLI |
| **Criação de agentes** | Tópicos + actions + generative answers | Agent Service (Responses API v2) + MCP | Agent loop + tool use + subagents + MCP |
| **Orquestração multi-agente** | ✅ (2026, agentes multi-agente) | ✅ (workflows + agent framework) | ✅ (subagents + sessions; A2A não nativo) |
| **RAG/knowledge** | ✅ Native (SharePoint, conectores) | ✅ Azure AI Search, Knowledge, Content Understanding | ❌ Não nativo — você implementa (ou usa MCP) |
| **Guardrails/governança** | M365 Admin, DLP, Purview | Azure RBAC, VNet, CMK, Content Safety | Permission system + sandbox (SDK); sem RBAC corporativo |
| **Observabilidade** | Análises do Copilot Studio | Azure Monitor + evals built-in | Hooks + Anthropic Console |
| **Deploy/canais** | Teams, web, WhatsApp, mobile (nativo) | Qualquer app via SDK/REST | Qualquer app via SDK; você gerencia infra |

---

## 3. Integração com dados da empresa

| Dimensão | Copilot Studio | Microsoft Foundry | Anthropic Claude |
|----------|----------------|-------------------|------------------|
| **Dados M365** (SharePoint, OneDrive, Teams) | ✅ **Nativa** (Graph, permissões existentes) | ⚠️ Via Graph/conectores | ❌ Via Graph API/MCP (você constrói) |
| **Dataverse / Power Platform** | ✅ Nativo | ⚠️ Via conectores | ❌ |
| **Dados em banco próprio** | ⚠️ Via conectores/Power Automate | ✅ Cosmos DB, SQL, AI Search | ⚠️ Via MCP/database connectors |
| **Fontes de conhecimento** | Sites/SharePoint, custom knowledge | Knowledge + Azure AI Search (multi-modal) | ❌ Não tem nativo — contexto via prompt/tools |
| **Dados não estruturados** | ⚠️ Parcial | ✅ Content Understanding (docs, áudio, vídeo) | ⚠️ Multimodal via prompt, sem pipeline |
| **Governança de acesso** | M365 (permissões do usuário) | Azure RBAC + network isolation | Permissions do SDK (por tool) |

> **Leitura prática:** se o dado vive **dentro do Microsoft 365**, Copilot Studio é o caminho
> de menor fricção — ele herda as permissões do usuário automaticamente. Se o dado vive em
> **bancos/produção própria**, Foundry (Azure) entrega o pipeline completo de RAG gerenciado.
> Claude exige que você monte o RAG, mas a integração via MCP fica **reutilizável e agnóstica**.

---

## 4. Custo

| Dimensão | Copilot Studio | Microsoft Foundry | Anthropic Claude |
|----------|----------------|-------------------|------------------|
| **Modelo de preço** | Licença M365 + capacidade/mensagens | Azure PAYG (por token/consumo) | API pay-per-token (+ créditos de uso do SDK) |
| **Licença base** | Microsoft 365 + Copilot (pay per user) | Azure subscription | Conta Anthropic API |
| **Custo de entrada** | Custo de licença M365 (varia por plano) | Baixo (PAYG, free tier de teste) | Baixo (PAYG, tiers grátis/5$/crédito) |
| **Custo em escala** | Previsível (por usuário/capacidade) | Variável (tokens + serviços) | Variável (tokens, prompt caching reduz) |
| **Custo da certificação** | AB-620: ~US$ 165 (60–80 h) | AI-103: ~US$ 165 (80–120 h) | Academy: **US$ 0** |

---

## 5. Curva de aprendizado

| Dimensão | Copilot Studio | Microsoft Foundry | Anthropic Claude |
|----------|----------------|-------------------|------------------|
| **Curva** | ⭐ Baixa (no-code) | ⭐⭐⭐ Média-alta (Python + Azure) | ⭐⭐⭐⭐ Alta (Python + conceitos de agente) |
| **Pré-requisito** | Conhecer M365; zero código | Python + conceitos de cloud | Python/TS + LLMs |
| **Tempo até "hello world"** | Horas | Dias | Dias |
| **Tempo até produção** | Semanas | 1–3 meses | 1–3 meses |
| **Você aprende** | Tópicos, Power Fx, conectores, RAG no Copilot Studio | Foundry, RAG, avaliação, governança, custo | Agent loop, tool use, MCP, subagents, permissões |

---

## 6. Quando usar qual

### Escolha **Copilot Studio (AB-620)** quando:

- Sua empresa **já vive no Microsoft 365** (Teams, SharePoint, Outlook)
- Você precisa de um agente **em produção rápido, sem time de engenharia**
- Quer que o agente **respeite as permissões existentes do usuário** (Graph)
- Precisa publicar em **canais prontos** (Teams, web, WhatsApp)
- É perfil **citizen developer / analista de negócio**

### Escolha **Microsoft Foundry (AI-103)** quando:

- Você é **desenvolvedor Python** construindo apps/agentes de IA
- Precisa de **múltiplos modelos** (GPT, Claude, Llama) no mesmo catálogo
- Precisa de **RAG enterprise** com Azure AI Search e Content Understanding
- Requer **governança forte** (RBAC, VNet, CMK, compliance) em Azure
- O agente será **embutido em produto**, não em canais M365

### Escolha **Anthropic Claude (Agent SDK + MCP)** quando:

- Você já decidiu que **Claude é o modelo** (melhor em código/agentes)
- Quer o **ferramental mais maduro para agentes de código** (Claude Code, Agent SDK)
- Valoriza **abertura**: MCP é padrão da indústria, seu agente fica **agnóstico**
- Não quer depender de plataforma cloud proprietária (roda em Bedrock/Vertex/Azure ou API direta)
- Quer começar **sem custo de certificação** (Academy gratuita)

### Use combinações:

| Combinação | Cenário |
|------------|---------|
| **Copilot Studio + Foundry** | O par Microsoft completo: agentes M365 (AB-620) + agentes de produto em Azure (AI-103) — perfil mais valorizado em empresas Microsoft |
| **Claude + Foundry/Bedrock/Vertex** | Melhor dos dois mundos: modelo Claude + governança e residência de dados da cloud |
| **Claude (SDK/MCP) + Copilot Studio** | Não conflitam: o SDK constrói agentes de código; o Copilot Studio cobre os copilotos M365 |

---

## 7. Tabela de equivalência

| Conceito | Copilot Studio | Microsoft Foundry | Anthropic Claude |
|----------|----------------|-------------------|------------------|
| Unidade de agente | Copiloto/agente (tópicos) | Agent (Responses API v2) | Agent (Agent SDK) |
| Tools | Actions, conectores, API, MCP, Power Automate | Tool catalog + MCP | Tools nativas (read/write/bash/web) + MCP |
| RAG | Knowledge/fontes (SharePoint, sites) | Knowledge + Azure AI Search | Contexto manual / MCP |
| Guardrails | M365 DLP/Purview | Content filters + guardrails | Permissions + sandbox do SDK |
| No-code | ✅ | ⚠️ Workflows visuais | ❌ |
| Certificação | **AB-620** | **AI-103** | Academy (gratuita) |
| Modelo próprio | GPT (Azure OpenAI) | Qualquer (1.900+) | Claude |

---

## 8. Resumo executivo

1. **Copilot Studio** resolve o caso "agente dentro do Microsoft 365, rápido, sem código" —
   certificação **AB-620** (60–80 h, ~US$ 165).
2. **Microsoft Foundry** resolve o caso "agente de produto com código, multi-modelo, RAG e
   governança Azure" — certificação **AI-103** (80–120 h, ~US$ 165).
3. **Anthropic Claude** resolve o caso "agente de código/IA com o melhor modelo e stack aberta
   (MCP)" — certificação **gratuita** (Academy).
4. **Não são concorrentes puros:** Copilot Studio é a camada de *copilotos M365*; Foundry é a
   camada de *plataforma de agentes de produto*; Claude é a camada de *modelo/SDK*.
5. O perfil completo de 2026 nas empresas Microsoft é **AB-620 + AI-103**; o perfil de
   máximo valor técnico é **Claude (SDK) + MCP** rodando na cloud da sua escolha.

---

*Fontes: trilhas internas (trilha-copilot.md, trilha-azure.md, trilha-anthropic.md),
docs oficiais Microsoft Learn (AB-620, AI-103, Copilot Studio), docs Anthropic
(code.claude.com/docs/en/agent-sdk, MCP). Dados de jul/2026 — verifique as páginas oficiais
antes de agendar provas ou decidir stack.*

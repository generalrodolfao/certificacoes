# Copilot vs Fabric vs Foundry

**AI-901 — Material de Estudo**  
Julho 2026

---

## 1. Visão Geral de Alto Nível

| Produto | Categoria | Público-alvo | O que faz |
|---------|-----------|---------------|-----------|
| **Microsoft Copilot** | Assistente de produtividade pessoal | Usuários de negócio (todos) | Aumenta a produtividade individual em apps do M365 (Word, Excel, Teams, Outlook) |
| **Microsoft Fabric** | Plataforma de dados e analytics | Cientistas de dados, engenheiros de dados, analistas de BI | Plataforma SaaS unificada para ingestion, transformação, análise, BI e ciência de dados |
| **Microsoft Foundry** | Plataforma de desenvolvimento de IA | Desenvolvedores de IA, engenheiros de IA | Plataforma para construir, implantar e governar agentes e apps de IA com 1.900+ modelos |

---

## 2. Comparação Detalhada

### 2.1 Microsoft Copilot

**O que é:** Assistente de IA integrado ao Microsoft 365 que ajuda usuários a criar documentos, analisar planilhas, resumir e-mails e reuniões, gerar apresentações e muito mais — tudo dentro dos apps que já usam.

**Como funciona:**
- Conecta-se ao **Microsoft Graph** para acessar e-mails, chats, documentos e reuniões do usuário
- Usa **LLMs** (modelos de linguagem grandes) coordenados para gerar respostas
- Respeita permissões existentes — só mostra dados que o usuário já tem acesso
- Inclui **Copilot Chat** (versão gratuita básica) e **Microsoft 365 Copilot** (licença add-on paga)

**Onde é usado:**
- Word (criar/resumir documentos)
- Excel (fórmulas, insights, gráficos)
- PowerPoint (criar apresentações)
- Outlook (resumir threads, coaching de tom)
- Teams (resumir chats, reuniões, chamadas)
- Loop, OneNote, Forms, Whiteboard

**Licenciamento:**
- **Copilot Chat:** Gratuito (incluído no M365) — usa dados da web + dados que o usuário fornece
- **Microsoft 365 Copilot:** Licença add-on paga — acesso completo a dados organizacionais via Graph

**Importante para AI-901:** Copilot é um **produto consumível** de IA, não uma plataforma de desenvolvimento. Você não constrói soluções de IA com Copilot — você usa Copilot para ser mais produtivo.

---

### 2.2 Microsoft Fabric

**O que é:** Plataforma SaaS unificada de **dados e analytics** que cobre todo o ciclo de vida dos dados: ingestão, transformação, armazenamento, análise, BI e ciência de dados.

**Componentes principais:**
| Componente | Função |
|------------|--------|
| **OneLake** | Data lake unificado (central lógico de dados) |
| **Data Factory** | Integração e transformação de dados (200+ conectores) |
| **Data Engineering** | Processamento com Apache Spark, notebooks |
| **Data Warehouse** | SQL data warehouse em formato Delta Lake |
| **Data Science** | ML models, experiment tracking, integração Azure ML |
| **Real-Time Intelligence** | Análise de streaming de dados (IoT, logs, etc.) |
| **Power BI** | Visualização, dashboards, relatórios |
| **Databases** | Banco de dados SQL transacional |
| **Fabric IQ** | Camada de semântica de negócio (ontologia, planos, graph) |

**Arquitetura:**
- SaaS — não precisa gerenciar infraestrutura
- **OneLake** como repositório único (evita silos de dados)
- Todos os workloads compartilham o mesmo storage e governance
- Integração com **Microsoft Purview** para governança
- Integração com **Microsoft Foundry** para workloads de ML/AI

**Importante para AI-901:** Fabric é sobre **dados**, não sobre desenvolvimento de agentes de IA. Ele pode se integrar ao Foundry para cenários de ML, mas não é uma plataforma para construir agentes ou apps de IA — é uma plataforma de analytics.

---

### 2.3 Microsoft Foundry

**O que é:** Plataforma unificada para **desenvolvimento de soluções de IA** — construir, otimizar e governar agentes e aplicações de IA (foco do AI-901).

**Componentes principais:**
| Componente | Função |
|------------|--------|
| **Agents** | Agentes de IA com system instructions, tools, knowledge, memory, guardrails |
| **Model Catalog** | 1.900+ modelos (Microsoft, OpenAI, Anthropic, Meta, etc.) |
| **Tools & Knowledge** | MCP servers, ferramentas, bases de conhecimento, memória |
| **Foundry Tools** | Conjunto de serviços de IA (Azure Language, Speech, Content Understanding, Computer Vision) |
| **Workflows** | Orquestração de múltiplos passos de IA |
| **Playground** | Ambiente interativo para testar modelos e prompts |
| **Observability** | Tracing, monitoramento, avaliação de agentes |
| **Governance** | RBAC, content filters, network isolation, Azure Policy |

**O que você pode construir:**
- Agentes de IA com prompt engineering
- Chatbots com RAG (Retrieval-Augmented Generation)
- Aplicações de visão computacional
- Soluções de extração de informações (Content Understanding)
- Análise de texto e fala
- Aplicações multimodais

**Portal:** https://ai.azure.com

**SDK:** `azure-ai-projects` (Python)

**Evolução:**
- Antes chamado: Azure AI Studio → Azure AI Foundry → **Microsoft Foundry**
- Antes: Azure AI Services → agora: **Foundry Tools**
- Antes: Assistants API (v0.5/v1) → agora: **Responses API (Agents v2)**

**Importante para AI-901:** Foundry é o **tópico principal do exame** (55-60% da prova). É a plataforma onde você implementa soluções de IA no Azure.

---

## 3. Tabela Comparativa Direta

| Característica | Copilot | Fabric | Foundry |
|----------------|---------|--------|---------|
| **Propósito** | Produtividade pessoal | Analytics & dados | Desenvolvimento de IA |
| **Público** | Usuários de negócio | Engenheiros/cientistas de dados | Desenvolvedores de IA |
| **Modelo de entrega** | SaaS (integrado M365) | SaaS (Plataforma) | PaaS/SaaS (Portal + SDK) |
| **Modelos de IA** | LLMs coordenados pela Microsoft | ML via integração Foundry | 1.900+ modelos (catálogo) |
| **Agentes** | Limitado (M365 Agents) | ❌ Não | ✅ Completo (tools, knowledge, MCP) |
| **Storage** | Microsoft Graph | OneLake (data lake) | Projetos Foundry |
| **Programabilidade** | Baixa (prompts) | Média (notebooks, SQL, Spark) | Alta (SDK Python, REST API) |
| **Licenciamento** | Incluso / Add-on pago | Capacidade (Fabric Capacity) | Pay-per-use (Azure) |
| **Cai no AI-901?** | ❌ Conceitual apenas | ❌ Conceitual apenas | ✅ **55-60% da prova** |

---

## 4. Como os Três se Relacionam

```
               ┌─────────────────────────────────┐
               │       Microsoft Copilot          │
               │  (Assistente de produtividade)   │
               │  Usa Graph + LLMs para ajudar    │
               │  usuários em Word, Excel, Teams  │
               └──────────┬──────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────┐
│                   Microsoft Fabric                   │
│            (Plataforma de Dados & Analytics)          │
│                                                      │
│  OneLake ─ Data Factory ─ Data Eng ─ DW ─ RTI ─ BI  │
│                                                      │
│  Fabric IQ (semântica de negócio)                    │
│         │                                            │
│         ▼                                            │
│  Integração com Foundry para ML/AI                   │
└──────────────────────┬──────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────┐
│                 Microsoft Foundry                     │
│          (Plataforma de Desenvolvimento de IA)        │
│                                                      │
│  Model Catalog ─ Agents ─ Tools/MCP ─ Workflows      │
│  Content Understanding ─ Speech ─ Vision ─ Text      │
│                                                      │
│  Portal: ai.azure.com  │  SDK: azure-ai-projects     │
└─────────────────────────────────────────────────────┘
```

### Cenários de uso combinado

| Cenário | Copilot | Fabric | Foundry |
|---------|---------|--------|---------|
| Um executivo quer resumir e-mails no Outlook | ✅ | ❌ | ❌ |
| Um engenheiro de dados precisa transformar 5TB de dados | ❌ | ✅ | ❌ |
| Um desenvolvedor quer criar um agente que analisa recibos | ❌ | ❌ | ✅ |
| Um analista quer criar um dashboard de vendas no Power BI | ❌ | ✅ | ❌ |
| Um dev quer criar um chatbot que responde com base em documentos PDF | ❌ | ❌ | ✅ |
| Um usuário quer gerar uma apresentação no PowerPoint com IA | ✅ | ❌ | ❌ |
| Uma empresa quer extrair informações de vídeos automaticamente | ❌ | ❌ | ✅ (Content Understanding) |
| Um time de dados quer treinar e deployar um modelo de ML | ❌ | ✅ (Data Science) | ✅ (Model Catalog) |

---

## 5. O que a Microsoft diz (fontes oficiais)

| Produto | Definição oficial |
|---------|-------------------|
| **Copilot** | "AI-powered tool that helps with your work tasks. Users enter a prompt and Copilot responds with AI-generated information grounded in your organizational data." |
| **Fabric** | "An all-in-one analytics solution that covers everything from data movement to data science, real-time analytics, and business intelligence." |
| **Foundry** | "A trusted platform that empowers developers to drive innovation and shape the future with AI in a safe, secure, and responsible way. Unifies agents, models, and tools under a single management grouping." |

---

## 6. Para o exame AI-901

O que você precisa saber sobre cada um:

- **Copilot:** Saiba que existe como conceito de IA integrada ao M365, mas **não é plataforma de desenvolvimento**. Diferenciar Copilot Chat (gratuito) de M365 Copilot (licença paga).
- **Fabric:** Saiba que é uma plataforma de **dados e analytics**, que tem integração com Foundry para ML. Não é o foco do exame.
- **Foundry:** **É o foco do exame.** Domine o portal, agents, model catalog, tools/MCP, Content Understanding, Speech, Vision, SDK Python, playground, parâmetros de modelo (temperature, top_p, etc.), deployment e governança.

### Links oficiais

- Copilot: https://learn.microsoft.com/en-us/microsoft-365/copilot/
- Fabric: https://learn.microsoft.com/en-us/fabric/
- Foundry: https://learn.microsoft.com/en-us/azure/foundry/what-is-foundry
- Foundry portal: https://ai.azure.com

# Material de Estudo — AI-901: Fundamentos de IA do Microsoft Azure

Data: Julho 2026
Fontes: Microsoft Learn + YouTube (Microsoft Mechanics, Microsoft Developer, Solved Systems, Powercademy, AzureBrasil Cloud)

---

## Índice

1. [Microsoft Learn — Entenda o Azure](#1-microsoft-learn--entenda-o-azure)
2. [Microsoft Foundry — O que é e evolução da plataforma](#2-microsoft-foundry--o-que-é-e-evolução-da-plataforma)
3. [Arquitetura do Microsoft Foundry](#3-arquitetura-do-microsoft-foundry)
4. [Resumo Consolidado do Foundry](#4-resumo-consolidado-do-microsoft-foundry)
5. [Foundry Tools — Catálogo de Serviços de IA](#5-foundry-tools--catálogo-de-serviços-de-ia)
6. [Vídeo 1 — Microsoft Foundry: AI app & agent factory (Microsoft Mechanics)](#6-vídeo-1--microsoft-foundry-ai-app--agent-factory)
7. [Vídeo 2 — AI Toolkit + GitHub Copilot Pt.1: Environment Setup (Microsoft Developer)](#7-vídeo-2--ai-toolkit--github-copilot-pt1-environment-setup)
8. [Vídeo 3 — Intro to Azure AI Foundry | Setup Guide & First Steps (Solved Systems)](#8-vídeo-3--intro-to-azure-ai-foundry--setup-guide--first-steps)
9. [Vídeo 4 — Microsoft Foundry Full Tutorial (Powercademy)](#9-vídeo-4--microsoft-foundry-full-tutorial-from-basics-to-agentic-ai)
10. [Vídeo 5 — Knowledge & Grounding (AzureBrasil Cloud)](#10-vídeo-5--knowledge--grounding-rag-no-foundry)
11. [Vídeo 6 — Study Cram (John Savill)](#11-vídeo-6--ai-901-study-cram-john-savill)
12. [Vídeo 7 — AI Show: Build your own copilot (Part 1)](#12-vídeo-7--ai-show-build-your-own-copilot-with-foundry-part-1)
13. [Glossário de Termos](#13-glossário-de-termos)
14. [Como usar este material](#14-como-usar-este-material)
15. [Próximo passo: AI-102 (Azure AI Engineer)](#15-próximo-passo-ai-102-azure-ai-engineer)

---

## 1. Microsoft Learn — Entenda o Azure

**Módulo:** Get started with AI in Azure — Unidade 2
**Link:** https://learn.microsoft.com/pt-br/training/modules/get-started-with-ai-in-azure/2-what-is-azure

### O que é Microsoft Azure

O Microsoft Azure é uma das principais plataformas de nuvem do mundo. Uma plataforma de nuvem é uma coleção de serviços que você pode usar pela Internet em vez de executar tudo em seu próprio computador ou servidor.

### Quatro categorias principais de serviços

| Categoria | Descrição |
|-----------|-----------|
| **Computação** | Capacidade de executar aplicativos, programas e cargas de trabalho na nuvem (aluguel de computadores na nuvem com escalabilidade) |
| **Armazenamento** | Serviços para salvar e gerenciar dados na nuvem (arquivos, bancos de dados, imagens, backups) |
| **Rede** | Ferramentas que conectam recursos de nuvem entre si, à Internet ou à organização |
| **Serviços de Aplicativo** | Plataformas prontas para criar, hospedar e executar aplicativos sem gerenciar servidores subjacentes |

### Estrutura Organizacional do Azure

```
Locatário (Tenant)
  └── Assinatura (Subscription)
        └── Grupo de Recursos (Resource Group)
              └── Recursos (Resources)
```

- **Locatário (Tenant):** Base e identidade da organização na nuvem Microsoft. Espaço dedicado e seguro. Criado automaticamente quando a empresa se inscreve no Azure ou Microsoft 365.
- **Assinatura (Subscription):** Contêiner de cobrança. Vincula o uso a uma forma de pagamento. Define limites de custo, cotas e controle de acesso.
- **Grupo de Recursos (RG):** Pastas que contêm recursos relacionados do Azure para gerenciamento conjunto. Permite permissões e políticas personalizadas.
- **Recurso (Resource):** Qualquer serviço individual ou objeto criado no Azure (conta de armazenamento, banco de dados, recurso do Foundry). Cada recurso tem: tipo, configurações, nome único, ID e controles de acesso.

### Ao configurar um recurso, você escolhe:

- **Região** — onde o recurso é implantado
- **Camada de desempenho** — associada ao custo
- **Permissões e segurança**

### Portal do Azure

Acessível em https://portal.azure.com. Interface web centralizada para:
- Criar e gerenciar recursos de nuvem
- Implantar e configurar serviços
- Monitorar uso, desempenho e integridade
- Gerenciar identidades, funções e políticas
- Visualizar faturamento e custos
- Acessar serviços especializados como Microsoft Foundry

Também é possível criar recursos **programaticamente** via CLI do Azure ou scripts, para automação e redução de erros manuais.

---

## 2. Microsoft Foundry — O que é e evolução da plataforma

**Link oficial:** https://learn.microsoft.com/en-us/azure/foundry/what-is-foundry
**Portal:** https://ai.azure.com

### Definição

Microsoft Foundry unifica **agentes, modelos e ferramentas** sob um único grupo de gerenciamento com capacidades enterprise-ready: tracing, monitoramento, avaliações e configurações customizáveis de setup.

### O que você pode construir

| Capacidade | Descrição |
|------------|-----------|
| **Agentes** | Agentes declarativos (prompt agents) no portal ou SDK, ou hosted agents que executam código próprio |
| **Modelos** | 1.900+ modelos de Microsoft, OpenAI, Anthropic, Meta e outros |
| **Tools & Knowledge** | Ferramentas integradas, memória, retrieval do tool catalog |

### Evolução da plataforma (crucial para o exame)

| Dimensão | Antigo | Novo |
|----------|--------|------|
| Marca | Azure AI Studio / Azure AI Foundry | **Microsoft Foundry** |
| Marca | Azure AI Services | **Foundry Tools** |
| Portal | Foundry (classic) | **Foundry (novo portal)** |
| API de Agentes | Assistants API (v0.5/v1) | **Responses API (Agents v2)** |
| Versionamento | `api-version` mensal | **Rotas estáveis v1** (`/openai/v1/`) |
| Modelo de recurso | Hub + Azure OpenAI + Azure AI Services | **Foundry resource único** (com projetos) |
| SDKs | Vários pacotes (`azure-ai-inference`, `azure-ai-generative`, `azure-ai-ml`) | **Unified project client** (`azure-ai-projects` 2.x) |
| Terminologia | Threads, Messages, Runs, Assistants | **Conversations, Items, Responses, Agent Versions** |

### Enterprise-ready

- **Observability:** Tracing, monitoramento e avaliação com dashboards integrados
- **Governança e segurança:** Microsoft Entra ID, RBAC, content filters, network isolation, Azure Policy
- **Management plane único:** Gerenciar agents, modelos e ferramentas como um único recurso Azure

---

## 3. Arquitetura do Microsoft Foundry

**Link oficial:** https://learn.microsoft.com/en-us/azure/foundry/concepts/architecture

### Hierarquia de recursos

```
Foundry Resource (top-level governance)
  ├── Model Deployments
  ├── Security Settings
  ├── Connections (Storage, Key Vault, AI Search)
  │
  └── Project 1 (development boundary)
  │     ├── Project Assets (files, agents, evaluations)
  │     └── Project-scoped RBAC
  │
  └── Project 2
        └── ...
```

- **Foundry resource:** Recurso Azure top-level onde você gerencia governance (networking, segurança, model deployments)
- **Project:** Limite de desenvolvimento dentro do Foundry resource. Times constroem e avaliam casos de uso isoladamente
- **Project assets:** Arquivos, agentes, avaliações e artefatos escopados ao projeto
- **Connected resources:** Azure Storage, Key Vault, Azure AI Search — recursos separados com seus próprios boundaries de governança

### Provedores de recurso

| Provider | Propósito | Serviços |
|----------|-----------|----------|
| `Microsoft.CognitiveServices` | Desenvolvimento agentic e GenAI com modelos pré-construídos | Foundry, Azure OpenAI, Speech, Language, Vision, Content Understanding |
| `Microsoft.Search` | Retrieval de conhecimento sobre seus dados | Azure AI Search |

### Tipos de deployment de modelo

| Tipo | Processamento de dados | Cobrança |
|------|----------------------|----------|
| **Global Standard** | Cross-region, gerenciado Azure | Pay-per-token |
| **Global Provisioned** | Cross-region, gerenciado Azure | Capacidade reservada por hora |
| **Global Batch** | Cross-region, gerenciado Azure | Preço batch |
| **Data Zone Standard** | Dentro do boundary da zona | Pay-per-token |
| **Data Zone Provisioned** | Dentro do boundary da zona | Capacidade reservada por hora |
| **Data Zone Batch** | Dentro do boundary da zona | Preço batch |
| **Standard (Regional)** | Região única | Pay-per-token |
| **Regional Provisioned** | Região única | Capacidade reservada por hora |
| **Developer** | Qualquer região (sem residência de dados) | Pay-per-token (apenas fine-tuning; 24h; sem SLA) |

### Modelos de rede (VNet)

| Modelo | Como funciona | Trade-off |
|--------|-------------|-----------|
| **Customer-managed VNet (BYO)** | Você fornece a VNet + subnet delegada. A plataforma injecta na sua subnet | Controle total; requer gerenciamento próprio |
| **Managed VNet** | Foundry gerencia a VNet por você | Setup mais simples; menos customização |

### RBAC — Separation of Concerns

- **Foundry User** (antigo Azure AI User) — para cada developer no escopo do Foundry resource
- **Foundry Owner / Account Owner / Project Manager** — papéis de gerenciamento
- Ações de **control plane** (criar deployments, projetos) são distintas de ações de **data plane** (construir agentes, avaliações, upload de arquivos)

### Segurança e storage

- **Managed storage:** Contas de storage gerenciadas pela Microsoft para upload de arquivos
- **BYO Storage:** Conecte sua própria conta Azure Storage
- **Agent state storage:** Basic (multi-tenant gerenciado) ou Standard (BYO para dados de conversas, arquivos, vector stores)
- **Customer-managed keys (CMK):** Criptografia com sua própria chave no Key Vault
- **BYO Key Vault:** Gerencie seus próprios segredos de conexão

---

## 4. Resumo Consolidado do Microsoft Foundry

### Visão Geral

O **Microsoft Foundry** (anteriormente Azure AI Studio / Azure AI Foundry) é uma plataforma em nuvem unificada e corporativa (PaaS/SaaS) para **construção, implantação, otimização e governança de aplicativos e agentes de IA**.

### Componentes Principais

| Componente | Descrição |
|------------|-----------|
| **Catálogo de Modelos** | 1.900+ modelos de fundação (Microsoft Phi, OpenAI GPT/o-series, Anthropic Claude, Meta Llama, Mistral, Cohere, DeepSeek). Suporta fine-tuning e roteamento entre modelos |
| **Foundry Agent Service** | Ambiente de execução gerenciado para agentes autônomos e fluxos multiagente. Usa a **Responses API (Agents v2)**, sucessora da Assistants API |
| **Foundry Tools** | Antigos Azure AI Services / Serviços Cognitivos. APIs prontas: Speech, Vision, Language, Translator, Content Understanding |
| **Foundry Knowledge & Grounding** | Camada de conhecimento e recuperação multi-fontes para agentes. Automatiza RAG com indexação, vetorização e chunking via Azure AI Search. Conecta-se a SharePoint, Fabric, OneLake, Blob Storage e Azure AI Search. Respeita permissões existentes. Usa MCP como padrão de integração |

### Desenvolvimento e Integração

- **Portal visual** `ai.azure.com` com Workflows no-code/low-code
- **SDK unificado** `azure-ai-projects` (Python)
- **MCP (Model Context Protocol)** nativo — padrão aberto para conectar agentes a sistemas externos
- Integração com GitHub Copilot, VS Code (AI Toolkit), Azure Logic Apps, Cosmos DB

### Governança, Segurança e Observabilidade

- **Hierarquia:** Foundry Resource (gestão) → Projects (desenvolvimento isolado)
- **Segurança:** VNet (BYO ou Managed), Private Link, Azure RBAC, CMK (Azure Key Vault)
- **Content Safety (Guardrails):** Filtros integrados para detectar ataques a prompts, alucinações e vazamento de dados sensíveis — avalia input, output, tool calls e tool responses
- **Observabilidade:** Tracing OpenTelemetry, monitoramento de tokens/latência, painel de Evaluations

### Tipos de Deployment

| Tipo | Escopo | Cobrança | Indicação |
|------|--------|----------|-----------|
| **Global Standard** | Cross-region | Pay-per-token | Baixa latência global |
| **Global Provisioned** | Cross-region | Capacidade reservada/hora | Carga previsível |
| **Global Batch** | Cross-region | Preço batch (~50% menor) | Grandes volumes assíncronos |
| **Data Zone Standard** | Zona (US/EU) | Pay-per-token | Compliance de dados |
| **Data Zone Provisioned** | Zona (US/EU) | Capacidade reservada/hora | Carga previsível com compliance |
| **Data Zone Batch** | Zona (US/EU) | Preço batch | Grandes volumes com compliance |
| **Standard (Regional)** | Região única | Pay-per-token | Dados não saem da região |
| **Regional Provisioned** | Região única | Capacidade reservada/hora | Baixa latência + residência |
| **Developer** | Qualquer região | Pay-per-token | Fine-tuning; sem SLA; 24h |

### Knowledge & Grounding (RAG no Foundry)

O Foundry oferece uma **camada de conhecimento e grounding** que conecta agentes a dados corporativos usando RAG (Retrieval-Augmented Generation). Este conjunto de capacidades elimina o esforço manual de indexação e recuperação.

**Como funciona:**

- **RAG automatizado:** Indexação e vetorização via Azure AI Search — chunking, embeddings e retrieval integrados
- **Múltiplas fontes de dados:** Conecta-se nativamente a SharePoint, Microsoft Fabric, OneLake, Azure Blob Storage e Azure AI Search
- **MCP (Model Context Protocol):** Padrão aberto para integrar sistemas externos aos agentes
- **Tool catalog:** Ferramentas integradas de retrieval, memória e conhecimento disponíveis no catálogo do Foundry
- **Permission-aware grounding:** Respeita controles de acesso existentes — agentes não vazam informações para usuários não autorizados
- **Consumo via SDK:** Pode ser consumido por aplicações em produção (.NET, Python) integrando agentes aos dados reais do negócio

---

## 5. Foundry Tools — Catálogo de Serviços de IA

**Link oficial:** https://learn.microsoft.com/en-us/azure/ai-services/what-are-ai-services

Foundry Tools (anteriormente **Azure AI Services**) são serviços cognitivos pré-construídos que você pode consumir via REST APIs e SDKs, sem precisar de conhecimento profundo em IA/ciência de dados.

### Serviços disponíveis

| Serviço | Descrição |
|---------|-----------|
| ![Speech icon](../reusable-content/ce-skilling/azure/media/ai-services/speech.svg) **Speech** | Speech-to-text, text-to-speech, tradução, reconhecimento de locutor |
| **Translator** | Tradução automática para 100+ idiomas |
| **Language** | NLP: análise de sentimento, extração de entidades, sumarização, detecção de PII, detecção de idioma |
| **Content Understanding** | Análise e compreensão de múltiplos tipos de mídia (documentos, imagens, áudio, vídeo) |
| **Document Intelligence** | Transformar documentos em soluções inteligentes (OCR, formulários) |
| **Vision** | Análise de imagens e vídeos: detecção de objetos, OCR, legendagem |
| **Azure AI Search** | Busca cloud com IA para apps mobile e web |
| **Content Safety** | Detecção de conteúdo indesejado (texto, imagens) |
| **Custom Vision** | Customizar reconhecimento de imagem para seu negócio |
| **Immersive Reader** | Auxílio à leitura e compreensão de texto |

### Serviços em retirada (não usar em novos projetos)

| Serviço | Descrição |
|---------|-----------|
| Anomaly Detector | Identificação de problemas potenciais |
| Content Moderator | Detecção de conteúdo ofensivo |
| Language Understanding (LUIS) | Compreensão de linguagem natural |
| Metrics Advisor | Detecção de anomalias em métricas |
| Personalizer | Experiências personalizadas |
| QnA Maker | FAQ e perguntas e respostas |

### Formas de uso

- **REST APIs + SDKs:** Acesso programático (Python, C#, Java, JavaScript)
- **CI/CD:** Azure DevOps e GitHub Actions para treino e deploy automatizados
- **Containers on-premises:** Deploy local para compliance/segurança
- **Treino de modelos customizados:** Bring your own data para estender modelos base

### Integração com ecossistema Azure

- Logic Apps, Power Automate (automação)
- Azure Functions, App Service (deploy)
- Apache Spark, Azure Databricks, Azure Synapse (big data)
- Containers Docker (on-premises)

---

## 6. Vídeo 1 — Microsoft Foundry: AI app & agent factory

**Link:** https://www.youtube.com/watch?v=C6rxEGJay70
**Canal:** Microsoft Mechanics
**Duração:** 12min 8s
**Publicação:** 3 dez 2025
**Visualizações:** ~166k

### Descrição oficial

"Never been easier to build, optimize, and govern AI apps and agents that understand your business context and deliver business impact. Our unified, interoperable AI platform enables developers to build faster and smarter, while organizations gain fleetwide security and governance in a unified portal."

Yina Arenas (CVP do Microsoft Foundry) demonstra como manter equipes de desenvolvimento e operações coordenadas.

### Capítulos do vídeo

| Timestamp | Capítulo |
|-----------|----------|
| 00:00 | Build AI apps and agents with Microsoft Foundry |
| 00:54 | Tour do portal Microsoft Foundry |
| 03:32 | Aba Build e Workflows |
| 05:03 | Como construir um app agentic |
| 07:02 | Avaliar performance do agente |
| 08:37 | Segurança e safety |
| 09:18 | Publicar seu app agentic |
| 09:41 | Pós-deployment |
| 11:36 | Wrap up |

### Principais pontos

- Microsoft Foundry é a plataforma unificada e interoperável para IA
- Antes chamado de Azure AI Foundry e Azure Cognitive Services
- Portal unificado em https://ai.azure.com
- Aba **Build** contém Workflows para orquestração
- Agentes podem ser avaliados, publicados e governados centralmente
- Segurança e governança são aplicadas fleet-wide (em todo o portfólio)

---

## 7. Vídeo 2 — AI Toolkit + GitHub Copilot Pt.1: Environment Setup

**Link:** https://www.youtube.com/watch?v=4KcpgQlFa58
**Canal:** Microsoft Developer
**Duração:** 5min 45s

### Descrição oficial

Parte 1 da série AI Toolkit + GitHub Copilot. Faz parte do workshop "Pet Planner".

### Capítulos

| Timestamp | Capítulo |
|-----------|----------|
| 00:00 | Introdução |
| 00:03 | Acesso a modelos de suporte com Copilot |
| 00:39 | Criar projeto Microsoft Foundry |
| 02:49 | Instalar extensões |
| 03:22 | Sign-in no Azure |
| 04:15 | Configurar o projeto Foundry padrão |

### Passos do setup

1. **Criar um projeto Microsoft Foundry** em https://ai.azure.com
2. **Instalar o AI Toolkit** (VS Code extension): https://aka.ms/AIToolkit
3. **Instalar extensões** necessárias no VS Code
4. **Fazer sign-in** na conta Azure
5. **Configurar o projeto Foundry padrão** no VS Code

### Links importantes

- Repositório do workshop: https://aka.ms/AIToolkit/workshop
- Instalar AI Toolkit: https://aka.ms/AIToolkit
- Setup Foundry: https://ai.azure.com
- Model Mondays: https://aka.ms/model-mondays
- Discord: https://aka.ms/insideMF/discord
- Fórum: https://aka.ms/insideMF/forum

---

## 8. Vídeo 3 — Intro to Azure AI Foundry | Setup Guide & First Steps

**Link:** https://www.youtube.com/watch?v=gKLEsHv8X6I
**Canal:** Solved Systems
**Playlist:** Azure AI Foundry series

### Descrição oficial

Setup passo a passo do Azure AI Foundry (agora Microsoft Foundry).

### O que você aprenderá

- ✅ Criar um Resource Group (RG) no Azure
- ✅ Deploy de uma instância do Azure AI Studio (AI Foundry)
- ✅ Navegar pelo dashboard overview e configurações principais
- ✅ Entender endpoints, keys e subscription details
- ✅ Explorar features de alto nível: model catalog, agents, templates, monitoring, governance

### Perfil do público

Desenvolvedores, cientistas de dados e empresas nos Estados Unidos, América Latina e global.

### Próximos vídeos da playlist

- Building AI agents with Azure AI Foundry
- Connecting OpenAI and custom models
- Fine-tuning and deploying enterprise-ready AI
- Best practices for scaling AI in the cloud

---

## 9. Vídeo 4 — Microsoft Foundry Full Tutorial: From Basics to Agentic AI (2026)

**Link:** https://www.youtube.com/watch?v=XHealU2WXho
**Canal:** Powercademy
**Duração:** ~31min

### Descrição oficial

"Microsoft Foundry is Microsoft's unified platform for building, grounding, deploying, and governing AI agents."

### Timestamps

| Timestamp | Conteúdo |
|-----------|----------|
| 0:00 | Introdução |
| 1:22 | Por que Foundry existe |
| 3:25 | O ciclo de vida do agente |
| 4:48 | Copilot Studio vs M365 Copilot vs Foundry |
| 7:29 | Componentes centrais do Foundry |
| 8:40 | Por que Foundry sobre outras ferramentas de IA |
| 11:19 | O demo que vamos construir |
| 12:00 | Criando um projeto |
| 14:20 | Tour da nova interface do Foundry |
| 15:22 | Criando seu primeiro agente |
| 16:00 | Seletor de modelos (1.900+ modelos) |
| 18:24 | Instructions, tools, knowledge, memory e guardrails |
| 20:53 | Painel esquerdo explicado |
| 21:14 | Construindo o agente |
| 24:32 | Conectando o MCP server do Microsoft Learn |
| 26:15 | Configurando aprovações de MCP tools |
| 26:40 | Construindo um Workflow |
| 31:14 | Wrap-up e próximos passos |

### Principais conceitos

- **Copilot Studio** vs **M365 Copilot** vs **Foundry**: Foundry é a plataforma para desenvolvedores construírem agentes customizados
- **1.900+ modelos** disponíveis no catálogo
- Um agente tem: **Instructions** (system prompt), **Tools** (MCP), **Knowledge** (bases de conhecimento), **Memory** (histórico), **Guardrails** (segurança)
- **MCP (Model Context Protocol)** conecta ferramentas externas ao agente
- **Workflows** permitem orquestrar múltiplos passos

### Recurso bônus

Success Kit gratuito: https://www.powercademy.com/success-kit

---

## 10. Vídeo 5 — Knowledge & Grounding (RAG no Foundry)

**Link:** https://www.youtube.com/watch?v=3Oh1EPmAUDs
**Canal:** AzureBrasil Cloud
**Idioma:** Português (Brasil)

### Descrição oficial

"Neste vídeo, mostro como utilizar o Foundry IQ com aplicações .NET na prática, consumindo agentes do Microsoft Foundry e integrando tudo em uma aplicação real."

### O que é a camada de conhecimento do Foundry

O Foundry oferece capacidades de **knowledge e grounding** (conhecimento e ancoragem) que conectam agentes a dados corporativos. O vídeo refere-se a isso como "Foundry IQ" (termo da comunidade), mas oficialmente estas são as capacidades de **RAG, grounding e knowledge sources** do Foundry.

### Principais pontos

- **Knowledge & Grounding** = camada de conhecimento e recuperação multi-fontes para agentes
- Automatiza RAG: **indexação e vetorização** via Azure AI Search — sem código manual
- Fontes suportadas: **SharePoint, Microsoft Fabric, OneLake, Azure Blob Storage, Azure AI Search**
- Usa **MCP (Model Context Protocol)** como padrão de integração
- **Permission-aware grounding:** respeita permissões existentes — não vaza dados sensíveis
- **Tool catalog:** ferramentas de retrieval e memória integradas
- Pode ser consumido por **aplicações .NET** em produção

### Aplicação prática

O vídeo demonstra a integração com uma aplicação .NET real, consumindo agentes do Foundry para responder perguntas com base em conhecimento empresarial.

---

## 11. Vídeo 6 — AI-901 Study Cram (John Savill)

**Link:** https://www.youtube.com/watch?v=a-yuXz_uV30
**Canal:** John Savill's Technical Training
**Duração:** ~1h (Study Cram completo)
**Idioma:** Inglês

### Conteúdo

Study Cram completo para o exame AI-901. John Savill é referência em certificações Microsoft — este vídeo condensa todos os tópicos da prova em uma sessão intensiva.

### Tópicos abordados

- Visão geral do exame e o que esperar
- IA Responsável (6 princípios)
- Cargas de trabalho de IA (NLP, visão, fala, extração)
- Microsoft Foundry: modelos, agentes, ferramentas
- Content Understanding
- Dicas e macetes para a prova

**💡 Assista este vídeo na semana da prova como revisão final.**

---

## 12. Vídeo 7 — AI Show: Build your own copilot with Foundry (Part 1)

**Link:** https://learn.microsoft.com/en-us/shows/ai-show/build-your-own-copilot-with-azure-ai-studio-part-1
**Série:** AI Show (Microsoft)
**Apresentadores:** Seth Juarez, Shané Winner
**Duração:** ~19min
**Publicação:** 2024 (Azure AI Studio — antecessor do Foundry)

### Conteúdo

Episódio do AI Show da Microsoft mostrando como criar apps de IA generativa (como um copilot de chat empresarial) usando o Azure AI Studio (hoje Microsoft Foundry).

### Capítulos

| Timestamp | Capítulo |
|-----------|----------|
| 00:00 | Introdução |
| 00:20 | Hoje no episódio |
| 00:40 | Overview do Azure AI Studio |
| 01:41 | Primeiros passos no Azure AI Studio |
| 09:22 | Adicionando uma fonte de dados |
| 12:40 | Construindo um índice |
| 15:11 | Avaliações manuais |
| 17:45 | Resumo Parte 1 |
| 19:05 | Saiba mais |

### Principais pontos

- Demonstração prática de **RAG (Retrieval-Augmented Generation)**: adicionar fonte de dados → construir índice → consultar com modelo
- **Prompt flow** para orquestrar a execução
- Como escalar de Proof of Concept (PoC) para produção
- Avaliações manuais para testar qualidade das respostas
- **Parte 2** dá continuidade com deployment e monitoramento

### Link relacionado

- Parte 2: https://learn.microsoft.com/en-us/shows/ai-show/build-your-own-copilot-with-azure-ai-studio-part-2

---

## 13. Glossário de Termos

| Termo | Definição |
|-------|-----------|
| **Microsoft Foundry** | Plataforma unificada da Microsoft para construir, otimizar e governar apps e agentes de IA (anteriormente Azure AI Foundry / Azure AI Studio) |
| **Foundry Tools** | Conjunto de serviços cognitivos pré-construídos (Speech, Language, Vision, Content Understanding...) — antigo Azure AI Services |
| **Foundry Resource** | Recurso Azure top-level que agrupa governance, model deployments, security settings e connections |
| **Foundry Project** | Sub-recurso dentro do Foundry Resource. Limite de desenvolvimento isolado para times construírem e avaliarem agentes |
| **Agente (Agent)** | Componente de IA que encapsula um modelo LLM com instruções, ferramentas, conhecimento e memória |
| **System Instructions** | Prompt de sistema que define o comportamento central de um agente |
| **MCP (Model Context Protocol)** | Protocolo para conectar ferramentas externas a agentes de IA |
| **Playground** | Ambiente interativo no Foundry para testar modelos e prompts |
| **Content Understanding** | Serviço do Foundry Tools para extrair informações de documentos, imagens, áudio e vídeo |
| **Foundry SDK** | SDK Python (azure-ai-projects 2.x) para interagir com o Foundry programaticamente |
| **Responses API** | API atual de agentes (Agents v2). Substitui a Assistants API (v0.5/v1) |
| **Temperature** | Parâmetro que controla a aleatoriedade das respostas (0 = determinístico, 1+ = criativo) |
| **Top P** | Parâmetro de nucleus sampling — considera tokens até probabilidade acumulada P |
| **RAG (Retrieval-Augmented Generation)** | Técnica de grounding que combina geração com recuperação de informações de fontes externas |
| **Knowledge & Grounding** | Camada de conhecimento e recuperação multi-fontes para agentes. RAG automatizado via Azure AI Search (indexação, vetorização, chunking). Conecta SharePoint, Fabric, OneLake, Blob Storage. Permission-aware. Usa MCP |
| **Global vs Regional Deployment** | Global = cross-region (Azure gerencia); Regional = região única (dados não saem da região) |
| **BYO VNet** | Modelo de rede onde você fornece sua própria VNet para o Foundry injectar containers |
| **Managed VNet** | Modelo de rede onde o Foundry gerencia a VNet por você |
| **RBAC (Role-Based Access Control)** | Controle de acesso baseado em papéis (Foundry User, Owner, Account Owner, Project Manager) |
| **Guardrails** | Mecanismos de segurança: content filters, risk detection em input/output/tool calls |
| **Workflow** | Sequência orquestrada de passos no Foundry para automação de tarefas de IA |

---

## 14. Como usar este material

1. **Leia este documento** para ter visão geral de todos os conceitos
2. **Assista cada vídeo** na sequência abaixo para aprofundamento prático
3. **Refaça o simulado** em `index.html`
4. **Consulte os comparativos** com LangChain e Bedrock na pasta `comparativos/`
5. **Pratique com código** na pasta `labs/` — exemplos Python do SDK azure-ai-projects
6. **Próximo passo:** AI-102 (Azure AI Engineer) — material em `../az102/plano-de-estudos.md`

### Documentos comparativos disponíveis

| Arquivo | Conteúdo |
|---------|----------|
| `comparativos/foundry-vs-langchain.md` | Foundry vs LangChain — componente por componente |
| `comparativos/foundry-vs-bedrock.md` | Foundry vs Amazon Bedrock — componente por componente |
| `comparativos/foundry-vs-claude.md` | Foundry vs Anthropic Claude — componente por componente |
| `comparativos/foundry-vs-openai.md` | Foundry vs OpenAI (ChatGPT + API + Codex) — componente por componente |
| `comparativos/foundry-vs-openclaw.md` | Foundry vs OpenClaw — assistente pessoal open-source |
| `comparativos/foundry-vs-openrouter.md` | Foundry vs OpenRouter — API gateway multi-provider |
| `comparativos/foundry-vs-hermes.md` | Foundry vs Nous Hermes — modelos open-source e function calling |
| `comparativos/foundry-vs-crewai.md` | Foundry vs CrewAI — framework multi-agente open-source |
| `comparativos/foundry-vs-copilotstudio.md` | Foundry vs Copilot Studio — copilotos M365 |
| `comparativos/resumo.md` | Matriz resumo dos 10 + árvore de decisão |
| `quickref.md` | Quick reference / cola sheet para revisão rápida |

### Ordem recomendada dos vídeos

1. Microsoft Learn — Entenda o Azure (conceitos base)
2. Vídeo 2 — AI Toolkit + GitHub Copilot Setup (ambiente)
3. Vídeo 3 — Intro to Foundry (primeiros passos)
4. **Sessão 2** — O que é Foundry + Evolução (documentação oficial)
5. **Sessão 3** — Arquitetura do Foundry (documentação oficial)
6. **Sessão 4** — Foundry Tools (catálogo de serviços)
7. Vídeo 1 — Foundry: AI app & agent factory (visão geral Microsoft)
8. Vídeo 4 — Foundry Full Tutorial (hands-on completo)
9. Vídeo 5 — Knowledge & Grounding (RAG na prática)
10. Vídeo 7 — AI Show: Build your own copilot (prática RAG)
11. Vídeo 6 — Study Cram John Savill (revisão final — assista na semana da prova)

---

## 15. Próximo passo: AI-102 (Azure AI Engineer)

Após dominar o AI-901, o próximo passo natural é o **AI-102 (Azure AI Engineer Associate)**, que aprofunda implementação com Python/C#.

**Material disponível em:** `../az102/plano-de-estudos.md`

### Diferenças principais

| AI-901 (Fundamentals) | AI-102 (Engineer) |
|----------------------|-------------------|
| Conceitos de IA | Implementar soluções de IA |
| Visão geral do Foundry | Configurar, deployar e governar Foundry |
| O que são agentes | Implementar soluções agenticas |
| O que é IA generativa | Implementar com prompt flow, RAG |
| O que é Content Understanding | Extrair com SDK e modelos customizados |
| Python básico | Python/C# avançado com SDK

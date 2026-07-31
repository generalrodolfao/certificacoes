# Microsoft Foundry vs OpenAI (ChatGPT / API / Codex)

**Comparativo componente por componente**  
Julho 2026

---

## 1. Visão Geral

| Dimensão | Microsoft Foundry | OpenAI (ChatGPT + API) |
|----------|------------------|----------------------|
| **Tipo** | Plataforma cloud de IA (PaaS/SaaS) | Modelo + API + Aplicativo ChatGPT |
| **Provedor** | Microsoft (Azure) | OpenAI |
| **Produtos** | Foundry (portal), Foundry Tools, Agents, SDK | ChatGPT (web/app), OpenAI API, Codex (modelo de código) |
| **Modelos** | 1.900+ (Microsoft, OpenAI, Anthropic, Meta, etc.) | GPT-4o, GPT-4.1, o3, o4-mini, DALL-E, Whisper, TTS |
| **Acesso via Foundry** | ✅ Nativo (modelos OpenAI no catálogo) | ❌ (via API própria ou Foundry) |
| **Foco** | Plataforma enterprise para agentes e apps de IA | Modelos de fronteira + API + aplicativo consumidor |

---

## 2. Comparação Componente por Componente

### 2.1 Modelos

| Aspecto | Foundry | OpenAI |
|---------|---------|--------|
| **Modelos próprios** | Phi, Florence (Microsoft) | GPT-4o, GPT-4.1, o3, o4-mini, DALL-E, Whisper, TTS |
| **Modelos de terceiros** | OpenAI, Anthropic, Meta, Mistral, Cohere, etc. | ❌ Apenas modelos OpenAI |
| **Catálogo** | 1.900+ modelos | ~15 modelos (GPT, o-series, DALL-E, Whisper, TTS) |
| **Modelos de código** | Phi + modelos do catálogo | GPT-4o (Codex foi absorvido) + GitHub Copilot |
| **Multi-modal** | Sim (texto, imagem, áudio, vídeo) | Sim (texto, imagem, áudio via GPT-4o) |
| **Geração de imagem** | Modelos do catálogo (DALL-E, Florence) | DALL-E 3 / DALL-E 4 |
| **Geração de áudio** | Azure Speech (TTS) | TTS API (modelo próprio) |
| **Fine-tuning** | Integrado ao Foundry | Sim (via API + Dashboard) |
| **Contexto** | Depende do modelo (até 2M) | Até 2M tokens (o1, o3) / 128K (GPT-4o) |
| **Raciocínio** | Modelos o-series no catálogo | o3, o4-mini (raciocínio avançado) |

### 2.2 Agentes

| Aspecto | Foundry | OpenAI |
|---------|---------|--------|
| **API de Agentes** | Responses API (Agents v2) | Responses API (OpenAI) + Assistants API (legado) |
| **Criação visual** | Portal (no-code) | ❌ (apenas código / GPTs no ChatGPT) |
| **System Instructions** | Campo dedicado | `instructions` parameter |
| **Tools** | Tool catalog + MCP | Code Interpreter, File Search, Function Calling |
| **MCP** | ✅ Nativo | ⚠️ Function calling (equivalente, não MCP nativo) |
| **Web search** | Bing Search (via tool) | Web search integration (GPT-4o) |
| **Memória** | Integrada ao agente | Assistants API (threads) / ChatGPT memory |
| **Guardrails** | Content filters + guardrails | Moderation API + content filters |
| **Hosting** | Gerenciado (Microsoft) | Gerenciado (OpenAI) |
| **Workflows** | Workflows visuais (portal) | ❌ Não tem |
| **GPTs (custom GPTs)** | ❌ | ✅ GPT Store (ChatGPT) |

### 2.3 ChatGPT vs Foundry Agents

| Aspecto | Foundry Agents | ChatGPT (GPTs) |
|---------|---------------|----------------|
| **Público** | Desenvolvedores enterprise | Usuários de negócio / consumidores |
| **Criação** | Portal + SDK | GPT Builder (conversacional) |
| **Distribuição** | Via aplicação própria | GPT Store / Compartilhamento |
| **Customização** | Completa (tools, MCP, code) | Limitada (instructions + knowledge) |
| **Integração** | Azure Services, APIs externas | Apenas OpenAI ecossistema |
| **Data privacy** | Azure data residency | Dados OpenAI |
| **Governança** | RBAC, network isolation, CMK | Limitada |

### 2.4 GitHub Copilot / Codex

| Aspecto | Foundry + AI Toolkit | GitHub Copilot (Codex) |
|---------|---------------------|----------------------|
| **Base** | Qualquer modelo do catálogo + AI Toolkit | GPT-4o (Codex foi unificado) |
| **IDE** | VS Code (AI Toolkit extension) | VS Code, JetBrains, Neovim, etc. |
| **Funcionalidade** | Code completion, chat, agent creation | Code completion, chat, CLI |
| **Customização** | Escolha o modelo base (GPT, Claude, Phi) | Fixo (modelo OpenAI) |
| **Contexto** | Projeto Foundry + código local | Repositório GitHub + código local |
| **Preço** | Azure PAYG | $10-39/user/mês |

### 2.5 RAG e Conhecimento

| Aspecto | Foundry | OpenAI |
|---------|---------|--------|
| **Vector store** | Azure AI Search (integrado) | Vector Store (Assistants API) |
| **Knowledge bases** | Knowledge + Foundry IQ | File Search (Assistants) |
| **Indexação** | Content Understanding | Upload manual de arquivos |
| **Chunking** | Automático (configurável) | Automático (pouco configurável) |
| **Retrieval** | Tool: knowledge | File Search tool |
| **Multi-fontes** | Docs, imagens, áudio, vídeo | Arquivos de texto + código |
| **Web search** | Bing (via tool) | Web search via GPT-4o |

### 2.6 Serviços Gerenciados (NLP, Speech, Visão)

| Aspecto | Foundry (Foundry Tools) | OpenAI |
|---------|------------------------|--------|
| **Análise de sentimento** | ✅ Azure Language (pronto) | ⚠️ Via GPT prompt |
| **Extração de entidades** | ✅ Azure Language (pronto) | ⚠️ Via GPT prompt |
| **Detecção de PII** | ✅ Azure Language (pronto) | ⚠️ Via GPT prompt |
| **Sumarização** | ✅ Azure Language + modelo generativo | ✅ GPT (excelente) |
| **Tradução** | ✅ Azure Translator (pronto) | ⚠️ Via GPT prompt |
| **Speech-to-text** | ✅ Azure Speech (pronto) | ✅ Whisper API |
| **Text-to-speech** | ✅ Azure Speech (pronto) | ✅ TTS API |
| **OCR / Visão** | ✅ Azure Vision (pronto) | ✅ GPT-4o multi-modal (via prompt) |
| **Moderação** | ✅ Content Safety | ✅ Moderation API |
| **Geração de imagem** | Modelos do catálogo (DALL-E, Florence) | ✅ DALL-E 3/4 |

### 2.7 Observabilidade

| Aspecto | Foundry | OpenAI |
|---------|---------|--------|
| **Tracing** | ✅ Built-in (dashboard Foundry) | ⚠️ Dashboard OpenAI (básico) |
| **Monitoramento** | ✅ Azure Monitor | ❌ Não tem |
| **Avaliações** | ✅ Built-in (evaluations) | ❌ Não tem (código manual) |
| **Métricas** | Token consumption, latency, errors | Dashboard usage |
| **Alertas** | ✅ Azure Monitor Alerts | ❌ |

### 2.8 Segurança e Governança

| Aspecto | Foundry | OpenAI |
|---------|---------|--------|
| **RBAC** | ✅ Azure RBAC | ⚠️ API keys + Projects (básico) |
| **Network isolation** | ✅ Private Link, VNet | ❌ Não tem |
| **CMK** | ✅ Azure Key Vault | ❌ Não tem |
| **Data residency** | ✅ Regional deployment | Limitado (EUA, UE) |
| **Audit** | ✅ Azure Policy | ❌ |
| **Compliance** | FedRAMP, HIPAA, SOC, ISO | SOC 2, HIPAA (enterprise) |
| **Private deployment** | ✅ VNet injection | ❌ (apenas API cloud) |

---

## 3. Diferenças Estratégicas

### Foundry + OpenAI = Relação única

Foundry é a **plataforma que hospeda modelos OpenAI** no Azure. Você pode acessar GPT-4o, o3, DALL-E, Whisper e TTS tanto pela API direta da OpenAI quanto pelo catálogo do Foundry.

| Aspecto | OpenAI via Foundry | OpenAI direto |
|---------|-------------------|---------------|
| **Endpoint** | `https://<foundry>.openai.azure.com` | `https://api.openai.com` |
| **Autenticação** | Azure AD + API keys | API keys |
| **Data residency** | Escolha da região Azure | EUA ou UE |
| **Network isolation** | Private Link, VNet | ❌ |
| **RBAC** | Azure RBAC | Projects + API keys |
| **Preço** | Mesmo preço OpenAI (via Azure) | Preço OpenAI direto |
| **SLA** | Azure SLA | OpenAI SLA (enterprise) |

### O que Foundry faz que OpenAI não faz

| Capacidade | Foundry | OpenAI |
|------------|---------|--------|
| 1.900+ modelos (não só OpenAI) | ✅ | ❌ |
| Serviços gerenciados (Speech, Vision, Language) | ✅ Ferramentas pré-construídas | ⚠️ Apenas modelos (Whisper, TTS, GPT) |
| Content Understanding multi-modal | ✅ | ❌ |
| Workflows visuais no-code | ✅ | ❌ |
| RBAC enterprise + Network isolation | ✅ | ❌ |
| Avaliações de agente built-in | ✅ | ❌ |
| Catálogo de ferramentas (MCP) | ✅ | ⚠️ Function calling |

### O que OpenAI faz que Foundry não faz

| Capacidade | OpenAI | Foundry |
|------------|--------|---------|
| ChatGPT (app consumidor) | ✅ | ❌ |
| GPT Store (marketplace de GPTs) | ✅ | ❌ |
| DALL-E (geração de imagem nativa) | ✅ Modelo próprio | ⚠️ Via catálogo |
| Whisper (STW nativo) | ✅ Modelo próprio | ⚠️ Azure Speech |
| Codex legado | ✅ (absorvido pelo GPT-4o) | ❌ |
| GitHub Copilot | ✅ (parceria Microsoft) | ❌ (AI Toolkit concorre) |
| o-series (raciocínio) | ✅ Nativo | ⚠️ Via catálogo |

---

## 4. Tabela de equivalência

| Conceito | Foundry | OpenAI |
|----------|---------|--------|
| Plataforma | Foundry resource | OpenAI Platform / ChatGPT |
| Modelo principal | Qualquer um do catálogo | GPT-4o / o3 / o4-mini |
| Agente | Agent (Responses API) | Assistants API / Responses API |
| Prompt do sistema | System Instructions | `instructions` / `system` |
| Ferramenta | Tool catalog + MCP | Function Calling + Code Interpreter + File Search |
| RAG | Knowledge + Azure AI Search | Vector Store + File Search |
| Workflows | Workflows (portal) | ❌ |
| Guardrails | Content filters + guardrails | Moderation API |
| Segurança | Azure RBAC + Private Link | API keys + Projects |
| Speech-to-text | Azure Speech (Foundry Tools) | Whisper API |
| Text-to-speech | Azure Speech (Foundry Tools) | TTS API |
| Geração de imagem | Modelos do catálogo (DALL-E, Florence) | DALL-E 3/4 |
| Visão | Azure Vision (Foundry Tools) | GPT-4o vision |
| NLP | Azure Language (Foundry Tools) | GPT via prompt |
| AVALIAÇÕES | ✅ Built-in | ❌ |
| Portal | ai.azure.com | platform.openai.com / chatgpt.com |
| SDK | `azure-ai-projects` | `openai` (Python/JS) |

---

## 5. Quando usar cada um

### Escolha Foundry quando:

- Precisa de **múltiplos provedores de modelo** (não só OpenAI)
- Precisa de **serviços gerenciados** além de LLMs (Speech, Vision, Language, Content Understanding)
- Construindo **agentes enterprise** com requirements de governança (RBAC, network isolation, compliance)
- Quer **workflows visuais** e avaliações built-in
- Precisa de **Content Understanding** para extrair dados de documentos, imagens, áudio e vídeo
- Prefere **data residency** controlada (escolher região Azure)

### Escolha OpenAI quando:

- Seu foco é **modelos OpenAI** (GPT-4o, o3, DALL-E) — melhor desempenho em certas tarefas
- Quer **ChatGPT** como interface consumidora
- Usa **GitHub Copilot** para desenvolvimento
- Precisa de **GPTs** (custom GPTs na GPT Store)
- Prefere **simplicidade** (API direta, sem plataforma complexa)

### Use ambos juntos:

- **Foundry como plataforma** — acessa modelos OpenAI via catálogo com governança Azure
- **OpenAI API** para casos específicos que precisam do endpoint direto
- **ChatGPT** para consumo — **Foundry** para desenvolvimento e deploy

# Microsoft Foundry vs Anthropic Claude

**Comparativo componente por componente**  
Julho 2026

---

## 1. Visão Geral

| Dimensão | Microsoft Foundry | Anthropic Claude |
|----------|------------------|-----------------|
| **Tipo** | Plataforma cloud de IA (PaaS/SaaS) | Modelo + API + Console web |
| **Provedor** | Microsoft (Azure) | Anthropic |
| **Modelo principal** | 1.900+ modelos (Microsoft, OpenAI, Anthropic, Meta, etc.) | Claude (Sonnet, Haiku, Opus) |
| **Entrega** | Portal + SDK + REST APIs | API REST + Console + Claude Code (CLI) |
| **Foco** | Construir, implantar e governar agentes e apps de IA | Modelo de linguagem seguro e alinhado |
| **Onde roda** | Azure Cloud | API Anthropic / Amazon Bedrock / Google Cloud / Azure Foundry |
| **Licenciamento** | Pay-per-use Azure | Pay-per-token API |

---

## 2. Comparação Componente por Componente

### 2.1 Modelos

| Aspecto | Foundry | Claude |
|---------|---------|--------|
| **Modelos próprios** | Phi, Florence (Microsoft) | Claude Sonnet, Haiku, Opus (Anthropic) |
| **Modelos de terceiros** | OpenAI, Anthropic, Meta, Mistral, Cohere, etc. | Não (apenas Claude) |
| **Catálogo** | 1.900+ modelos | 3 modelos (Sonnet, Haiku, Opus) |
| **Multi-modal** | Sim (texto, imagem, áudio, vídeo) | Sim (texto, imagem, áudio, vídeo no Opus/Sonnet) |
| **Code generation** | Via modelos do catálogo (GPT, Claude, etc.) | Claude Code (CLI nativo para terminal) |
| **Fine-tuning** | Integrado ao Foundry | Sim (via API) |
| **Contexto** | Depende do modelo (até 2M tokens em modelos como o1) | Até 200K tokens |

### 2.2 Agentes

| Aspecto | Foundry | Claude (Anthropic) |
|---------|---------|-------------------|
| **Criação de agentes** | Portal + SDK (Agents v2 / Responses API) | Anthropic API + tool use + Claude Code |
| **System Instructions** | Campo dedicado | `system` parameter na API |
| **Tools** | Tool catalog + MCP (nativo) | Tool use API + MCP (suporte em 2026) |
| **MCP** | ✅ Nativo (Model Context Protocol) | ✅ Suporte MCP via SDK (2026) |
| **Hosting** | Gerenciado (Microsoft) | Você gerencia (ou Claude Code local) |
| **Workflows** | Workflows visuais (portal) | ❌ Não tem (código manual) |
| **Guardrails** | Content filters integrados | Constitutional AI (built-in) + content filters |
| **Versionamento** | Agent Versions | ❌ Não tem nativo |

### 2.3 RAG e Conhecimento

| Aspecto | Foundry | Claude |
|---------|---------|--------|
| **Vector store** | Azure AI Search (integrado) | ❌ Não tem (você implementa) |
| **Knowledge bases** | Knowledge + Foundry IQ | ❌ Não tem nativo (contexto via prompt) |
| **Indexação** | Content Understanding | ❌ Não tem |
| **Chunking** | Automático | ❌ Manual |
| **Retrieval** | Tool: knowledge + MCP | Contexto manual via tool use |
| **Multi-fontes** | Sim (docs, imagens, áudio, vídeo) | Limitado (texto + imagens no prompt) |

### 2.4 Serviços Gerenciados (NLP, Speech, Visão)

| Aspecto | Foundry (Foundry Tools) | Claude |
|---------|------------------------|--------|
| **Análise de sentimento** | Azure Language (pronto, REST API) | Via prompt + Claude API |
| **Extração de entidades** | Azure Language (pronto) | Via prompt |
| **Detecção de PII** | Azure Language (pronto) | Claude consegue detectar via prompt |
| **Sumarização** | Azure Language + modelo generativo | Claude (excelente em sumarização) |
| **Tradução** | Azure Translator (pronto) | Claude traduz via prompt |
| **Speech-to-text** | Azure Speech (pronto) | ❌ Não tem |
| **Text-to-speech** | Azure Speech (pronto) | ❌ Não tem |
| **OCR / Visão** | Azure Vision (pronto) | Claude consegue ler imagens (multi-modal) |
| **Content Safety** | Content Safety (pronto) | Constitutional AI (built-in) |

**Diferença fundamental:** Claude é **um modelo** que você usa via API para fazer essas tarefas via prompt. Foundry oferece **serviços especializados** prontos (Speech, Vision, Language) + modelos generativos.

### 2.5 Ferramentas para Desenvolvimento

| Aspecto | Foundry | Claude |
|---------|---------|--------|
| **Portal web** | ai.azure.com (completo: playground, agents, monitoramento) | console.anthropic.com (playground básico) |
| **SDK** | `azure-ai-projects` (Python) | `anthropic` (Python, JS, Go, Java) |
| **CLI** | Azure CLI + AI Toolkit (VS Code) | Claude Code (CLI nativo para terminal) |
| **VS Code integration** | AI Toolkit extension | Claude Code (terminal integrado) |
| **Playground** | Completo (testar modelos, parâmetros, comparar) | Básico (testar prompt vs modelo) |
| **GitHub Copilot** | AI Toolkit + Copilot integrados | ❌ Não (concorrente indireto) |

### 2.6 Observabilidade

| Aspecto | Foundry | Claude |
|---------|---------|--------|
| **Tracing** | Built-in (dashboard Foundry) | ❌ Não tem nativo |
| **Monitoramento** | Azure Monitor | ❌ Não tem (logs da API) |
| **Avaliações** | Built-in (evaluations) | ❌ Não tem |
| **Métricas** | Token consumption, latency, errors | Dashboard Anthropic (básico) |

### 2.7 Segurança e Governança

| Aspecto | Foundry | Claude |
|---------|---------|--------|
| **RBAC** | Azure RBAC | ❌ API keys |
| **Network isolation** | Private Link, VNet injection | ❌ Não tem |
| **CMK** | Azure Key Vault | ❌ Não tem |
| **Audit** | Azure Policy, diagnostic logs | ❌ Logs da API |
| **Data privacy** | Data residency (regional deployment) | Dados processados pela Anthropic |
| **Compliance** | FedRAMP, HIPAA, SOC, ISO | SOC 2, HIPAA (enterprise) |

---

## 3. Diferenças Estratégicas

### O que Foundry faz que Claude não faz

| Capacidade | Foundry | Claude |
|------------|---------|--------|
| Catálogo com 1.900+ modelos | ✅ | ❌ (só Claude) |
| Speech-to-text / Text-to-speech | ✅ Serviço gerenciado | ❌ |
| OCR / Visão computacional | ✅ Serviço gerenciado | ⚠️ Apenas via prompt |
| Content Understanding multi-modal | ✅ | ❌ |
| Workflows visuais no-code | ✅ | ❌ |
| RBAC / Network isolation / CMK | ✅ Enterprise | ❌ |
| Avaliações de agente built-in | ✅ | ❌ |

### O que Claude faz que Foundry não faz

| Capacidade | Claude | Foundry |
|------------|--------|---------|
| Claude Code (CLI no terminal) | ✅ | ❌ (AI Toolkit é extensão VS Code) |
| Constitutional AI (alinhamento) | ✅ Built-in | ⚠️ Guardrails configuráveis |
| Contexto de 200K tokens | ✅ | Depende do modelo selecionado |
| Código aberto (partes) | ❌ | ❌ Ambos proprietários |

---

## 4. Tabela de equivalência

| Conceito | Foundry | Claude/Anthropic |
|----------|---------|-----------------|
| Plataforma | Foundry resource | Anthropic API + Console |
| Modelo principal | Qualquer um do catálogo | Claude Sonnet/Haiku/Opus |
| Agente | Agent (Responses API) | Tool use + messages API |
| Prompt do sistema | System Instructions | `system` parameter |
| Ferramenta | Tool catalog + MCP | Tool use API + MCP |
| RAG | Knowledge + Azure AI Search | Contexto manual |
| Guardrails | Content filters + guardrails | Constitutional AI |
| Segurança | Azure RBAC + Private Link | API keys |
| Speech | Azure Speech (Foundry Tools) | ❌ |
| Visão | Azure Vision (Foundry Tools) | Claude multi-modal |
| NLP | Azure Language (Foundry Tools) | Claude via prompt |
| CLI | AI Toolkit (VS Code) | Claude Code (terminal) |
| Portal | ai.azure.com | console.anthropic.com |
| SDK | `azure-ai-projects` | `anthropic` |

---

## 5. Quando usar cada um

### Escolha Foundry quando:

- Precisa de **mais que um modelo** — quer acessar GPT, Claude, Llama, Phi no mesmo lugar
- Precisa de **serviços gerenciados** (Speech, Vision, Language, Content Understanding)
- Construindo **agentes complexos** com tools, MCP, workflows, avaliações
- Requer **governança enterprise** (RBAC, network isolation, compliance)
- Quer **portal visual** para gerenciar todo o ciclo de vida

### Escolha Claude quando:

- Seu foco é **qualidade do modelo Claude** (melhor da classe em certas tarefas)
- Quer **Claude Code** para desenvolvimento no terminal
- Precisa de **Constitutional AI** como mecanismo de segurança
- Prefere **simplicidade** (API direta, sem plataforma complexa)
- O caso de uso é **chat/prompt** puro sem necessidade de serviços adicionais

### Use ambos juntos:

- **Foundry como plataforma** — acessa Claude (e outros modelos) via Model Catalog
- **Claude Code** para desenvolvimento local — Foundry para deploy e governança

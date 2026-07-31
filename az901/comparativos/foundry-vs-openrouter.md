# Microsoft Foundry vs OpenRouter

**Comparativo componente por componente**  
Julho 2026

---

## 1. Visão Geral

| Dimensão | Microsoft Foundry | OpenRouter |
|----------|------------------|------------|
| **Tipo** | Plataforma cloud de IA (PaaS/SaaS) | API Gateway / Roteador de LLMs |
| **Criado por** | Microsoft | OpenRouter, Inc. |
| **Licenciamento** | Pay-per-use (Azure) | Pay-per-token (créditos) |
| **O que faz** | Construir, implantar e governar agentes e apps de IA | Fornecer API unificada para 400+ modelos de 70+ providers |
| **Modelos** | 1.900+ integrados (catálogo próprio) | 400+ modelos (agrega de 70+ providers) |
| **Endpoint** | ai.azure.com + REST API própria | API compatível com OpenAI |
| **Foco** | Plataforma completa de desenvolvimento de IA | Middleware de API para LLMs |
| **Público** | Desenvolvedores enterprise | Desenvolvedores que querem multi-provedor |

---

## 2. Comparação Componente por Componente

### 2.1 Modelos

| Aspecto | Foundry | OpenRouter |
|---------|---------|------------|
| **Catálogo** | 1.900+ modelos (Microsoft, OpenAI, Anthropic, Meta, Mistral, Cohere, etc.) | 400+ modelos (OpenAI, Anthropic, Google, Meta, Mistral, DeepSeek, Qwen, etc.) |
| **Descoberta** | Model Catalog com busca/filtros | Models page com rankings, preços, uptime |
| **Providers** | Apenas Azure (Microsoft) | 70+ providers (OpenAI, Anthropic, Google, AWS, etc.) |
| **Modelos Microsoft** | ✅ Phi, Florence (nativos) | ⚠️ Via Azure provider |
| **OpenAI via Foundry** | ✅ Nativo | ⚠️ Via OpenAI provider |
| **Modelos open-source** | Alguns (Meta, Mistral) | ✅ Muitos (DeepSeek, Qwen, Nous, etc.) |
| **Fine-tuning** | ✅ Integrado | ❌ (apenas inferência) |

### 2.2 API e Integração

| Aspecto | Foundry | OpenRouter |
|---------|---------|------------|
| **API compatível com OpenAI** | ✅ Sim (Responses API) | ✅ Sim (100% compatível) |
| **SDK** | `azure-ai-projects` (Python) | SDK OpenAI (qualquer linguagem) |
| **Troca de modelo** | Seleciona no catálogo, redeploy | Muda `model:` no request |
| **Fallback automático** | ❌ (você gerencia) | ✅ Uptime optimization (failover entre providers) |
| **Roteamento** | Fixo (modelo escolhido) | ✅ Provider sorting (preço, velocidade, uptime) |
| **Batch** | ✅ Global Batch | ❌ |
| **Streaming** | ✅ | ✅ |
| **Vision** | ✅ Azure Vision + modelos multi-modal | ✅ Modelos que suportam |

### 2.3 Precificação

| Aspecto | Foundry | OpenRouter |
|---------|---------|------------|
| **Modelo de cobrança** | Azure PAYG + capacidade reservada | Pay-per-token (créditos) |
| **Preço** | Preço do modelo + Azure markup | Usually same ou menor que provider direto |
| **Free tier** | Conta gratuita Azure ($200 créditos) | ❌ (paga conforme uso) |
| **Capacidade reservada** | ✅ Provisioned Throughput | ❌ |
| **Batch discount** | ✅ Global Batch | ❌ |
| **Transparência** | Tabela de preços Azure | ✅ Rankings público de preços |
| **Rate limits** | Por deployment | Por chave (créditos) |

### 2.4 Agentes

| Aspecto | Foundry | OpenRouter |
|---------|---------|------------|
| **Criação de agentes** | ✅ Portal + SDK | ❌ (só API de chat) |
| **Tools / MCP** | ✅ Tool catalog + MCP nativo | ❌ (só passa function calling para o modelo) |
| **Memória** | ✅ Integrada ao agente | ❌ (você gerencia) |
| **Guardrails** | ✅ Content filters + guardrails | ❌ (você implementa) |
| **Workflows** | ✅ Workflows visuais | ❌ |

### 2.5 RAG

| Aspecto | Foundry | OpenRouter |
|---------|---------|------------|
| **Vector store** | ✅ Azure AI Search | ❌ |
| **Knowledge bases** | ✅ Knowledge + Foundry IQ | ❌ |
| **Content Understanding** | ✅ Multi-modal | ❌ |
| **Embeddings** | ✅ Modelos do Foundry | ✅ Apenas via API (pass through) |

### 2.6 Serviços Gerenciados

| Aspecto | Foundry | OpenRouter |
|---------|---------|------------|
| **Speech-to-text** | ✅ Azure Speech | ❌ |
| **Text-to-speech** | ✅ Azure Speech | ❌ |
| **Vision / OCR** | ✅ Azure Vision | ❌ |
| **NLP (sentimento, entidades)** | ✅ Azure Language | ❌ |
| **Content Safety** | ✅ Content Safety | ❌ |
| **Tradução** | ✅ Azure Translator | ❌ |

### 2.7 Observabilidade

| Aspecto | Foundry | OpenRouter |
|---------|---------|------------|
| **Tracing** | ✅ Built-in | ❌ Logs de uso |
| **Monitoramento** | ✅ Azure Monitor | ❌ Dashboard de uso |
| **Avaliações** | ✅ Built-in | ❌ |
| **Métricas** | Token consumption, latency, erros | Uso, gasto |

### 2.8 Segurança e Governança

| Aspecto | Foundry | OpenRouter |
|---------|---------|------------|
| **RBAC** | ✅ Azure RBAC | ❌ (API key) |
| **Network isolation** | ✅ Private Link, VNet | ❌ |
| **Data policies** | ✅ Regional deployment | ✅ Provider logging opt-in |
| **CMK** | ✅ Key Vault | ❌ |
| **Compliance** | FedRAMP, HIPAA, SOC | ❌ |

---

## 3. Diferenças Estratégicas

### Foundry é uma plataforma; OpenRouter é um gateway

```
Foundry:
  Model Catalog → Agents → Tools → Workflows → Deploy → Monitor
  ────────────────────────────────────────────────────────────────
  Tudo em um só lugar (plataforma completa)

OpenRouter:
  Sua App → OpenRouter API → Provider A (se cair, Provider B)
  ────────────────────────────────────────────────────────────────
  Apenas roteamento de API (não constrói, não gerencia)
```

### O que Foundry faz que OpenRouter não faz

| Capacidade | Foundry | OpenRouter |
|------------|---------|------------|
| Construir agentes visualmente | ✅ | ❌ |
| Workflows de IA | ✅ | ❌ |
| Serviços gerenciados (Speech, Vision, NLP) | ✅ | ❌ |
| Fine-tuning de modelos | ✅ | ❌ |
| Avaliações de qualidade | ✅ | ❌ |
| RBAC / Network isolation | ✅ | ❌ |
| Vector store + RAG integrado | ✅ | ❌ |
| Governança enterprise | ✅ | ❌ |

### O que OpenRouter faz que Foundry não faz

| Capacidade | OpenRouter | Foundry |
|------------|------------|---------|
| 70+ providers em um endpoint | ✅ | ❌ (só Azure) |
| Fallback automático entre providers | ✅ | ❌ |
| Rankings de preço/velocidade/uptime | ✅ | ❌ |
| BYO provider (qualquer API) | ✅ | ❌ (catálogo fixo) |
| SDK OpenAI 100% compatível | ✅ | ⚠️ SDK próprio |
| Roteamento otimizado (mais barato/rápido) | ✅ | ❌ |

---

## 4. Tabela de equivalência

| Conceito | Foundry | OpenRouter |
|----------|---------|------------|
| Tipo | Plataforma de IA | API Gateway |
| Modelos | 1.900+ (catálogo próprio) | 400+ (70+ providers) |
| Agentes | ✅ Portal + SDK | ❌ |
| API | Responses API (Foundry) | OpenAI-compatible |
| SDK | `azure-ai-projects` | OpenAI SDK |
| Fallback | ❌ | ✅ Automático |
| Roteamento | Fixo | ✅ Por preço/velocidade |
| Services (Speech, Vision) | ✅ Foundry Tools | ❌ |
| RAG | ✅ Azure AI Search | ❌ |
| Guardrails | ✅ Content filters | ❌ |
| RBAC | ✅ Azure RBAC | ❌ |
| Fine-tuning | ✅ | ❌ |
| Preço | PAYG + reservado | Pay-per-token (créditos) |

---

## 5. Quando usar cada um

### Use Foundry quando:

- Precisa de **plataforma completa** (agentes, tools, workflows, avaliações)
- Requer **serviços gerenciados** (Speech, Vision, Language)
- Precisa de **governança enterprise** (RBAC, compliance, network isolation)
- Quer **fine-tuning** de modelos
- Construindo **aplicações de IA** do começo ao fim

### Use OpenRouter quando:

- Já tem sua **própria aplicação** e só precisa de API
- Quer **múltiplos providers** com fallback automático
- Precisa do **melhor preço** (OpenRouter roteia para o provider mais barato)
- Quer **testar vários modelos** sem criar conta em cada provider
- Usa **SDK OpenAI** e não quer mudar de API

### Use ambos juntos:

- **Foundry** como plataforma de desenvolvimento (agentes, workflows, avaliações)
- **OpenRouter** como gateway para acessar modelos de múltiplos providers (DeepSeek, Qwen, Nous, etc.) que não estão no catálogo do Foundry
- Configure o agente Foundry para chamar OpenRouter como tool externa via MCP

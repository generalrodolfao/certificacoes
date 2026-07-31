# Microsoft Foundry vs Nous Hermes

**Comparativo componente por componente**  
Julho 2026

---

## 1. Visão Geral

| Dimensão | Microsoft Foundry | Nous Research (Hermes) |
|----------|------------------|----------------------|
| **Tipo** | Plataforma cloud de IA (PaaS/SaaS) | Pesquisa open-source + modelos + agente |
| **Criado por** | Microsoft | Nous Research (Teknium, etc.) |
| **Licenciamento** | Pay-per-use (Azure) | Open source (MIT / diversos) |
| **O que oferece** | Plataforma para construir agentes e apps de IA | Modelos open-source (Hermes), agente autônomo (Hermes Agent), frameworks |
| **Modelos** | 1.900+ (Microsoft, OpenAI, Anthropic, Meta, etc.) | Hermes 2 Pro, Hermes 3, Hermes 4 (baseados em Llama/Mistral) |
| **Agente** | Agent (portal + SDK) | Hermes Agent (autonomous agent) |
| **Foco** | Plataforma enterprise para desenvolvimento de IA | Open-source AI research, modelos acessíveis, agentes autônomos |
| **Código** | Fechado | Aberto (HuggingFace, GitHub) |

---

## 2. Comparação Componente por Componente

### 2.1 Modelos

| Aspecto | Foundry | Nous Hermes |
|---------|---------|-------------|
| **Quantidade** | 1.900+ modelos | 4-5 modelos principais (Hermes 2, 3, 4) |
| **Base** | Mistura de proprietários + open-source | Fine-tunes de Llama, Mistral (open-source) |
| **Tamanho** | De pequeno (Phi) a gigante (GPT, Claude) | 8B, 70B, 405B (baseados em Llama) |
| **Acesso** | Via Foundry API (cloud) | Download gratuito (HuggingFace) ou via API |
| **Fine-tuning próprio** | ✅ Integrado | ✅ Você pode fine-tunar (aberto) |
| **Raciocínio** | Via modelos o-series, Claude | Hermes 4 focado em reasoning |
| **Function calling** | Nativo (Responses API) | ✅ Hermes-Function-Calling framework |
| **JSON mode** | Nativo | ✅ Hermes JSON mode |
| **Multi-modal** | ✅ Completo (texto, imagem, áudio, vídeo) | ⚠️ Limitado (texto + imagem via base model) |

### 2.2 Agentes

| Aspecto | Foundry | Nous Hermes (Hermes Agent) |
|---------|---------|----------------------------|
| **Produto** | Agent (portal + SDK) | Hermes Agent (autonomous agent) |
| **Tipo** | Declarativo / Configurável | Autônomo (goal-oriented) |
| **Criação** | Portal + SDK (código baixo) | CLI + configuração |
| **Planejamento** | Workflows (orquestração visual) | ✅ GOAP (Goal-Oriented Action Planning) — reasoning em scratchpad |
| **Tool use** | Tool catalog + MCP | Function calling (tool descritas em JSON) |
| **Memória** | Integrada (conversation history) | Buffer de planejamento (scratch pad) |
| **Code execution** | Hosted agents | ✅ Pode executar código |
| **Autonomia** | Controlada (responde quando chamado) | ✅ Alta (planeja, executa, reflete) |
| **MCP** | ✅ Nativo | ❌ (function calling manual) |

### 2.3 Hermes-Function-Calling

| Aspecto | Foundry | Hermes-Function-Calling |
|---------|---------|------------------------|
| **Propósito** | Plataforma completa | Framework para function calling com Hermes |
| **Definição de tools** | Tool catalog + MCP | Decorator `@tool` + schema JSON |
| **Formato** | OpenAI-compatible | ChatML + `<tool_call>` XML tags |
| **Execução** | Gerenciada (Foundry executa) | Seu código executa as funções |
| **Recursão** | Automática (workflow) | Até `max_depth` iterações |
| **Validação** | Built-in | ✅ Pydantic validation |
| **JSON mode** | ✅ Nativo | ✅ Schema validation via Pydantic |

### 2.4 RAG e Conhecimento

| Aspecto | Foundry | Nous Hermes |
|---------|---------|-------------|
| **Vector store** | ✅ Azure AI Search | ❌ (você implementa) |
| **Knowledge bases** | ✅ Knowledge + Foundry IQ | ❌ |
| **Indexação** | ✅ Content Understanding | ❌ |
| **Embeddings** | ✅ Modelos do Foundry | ✅ Pode usar qualquer modelo open-source |
| **Chunking** | ✅ Automático (configurável) | ❌ (DIY) |

### 2.5 Serviços Gerenciados

| Aspecto | Foundry | Nous Hermes |
|---------|---------|-------------|
| **Speech** | ✅ Azure Speech | ❌ |
| **Vision** | ✅ Azure Vision | ⚠️ Via modelo base (ex: Llama 3.2 vision) |
| **NLP** | ✅ Azure Language | ⚠️ Via Hermes (prompt) |
| **Content Safety** | ✅ Content Safety | ❌ |
| **Tradução** | ✅ Azure Translator | ⚠️ Via Hermes (prompt) |

### 2.6 Observabilidade

| Aspecto | Foundry | Nous Hermes |
|---------|---------|-------------|
| **Tracing** | ✅ Built-in | ❌ (logs manuais) |
| **Monitoramento** | ✅ Azure Monitor | ❌ |
| **Avaliações** | ✅ Built-in | ❌ (DIY) |
| **Métricas** | Token, latência, erros | ❌ |

### 2.7 Segurança e Governança

| Aspecto | Foundry | Nous Hermes |
|---------|---------|-------------|
| **RBAC** | ✅ Azure RBAC | ❌ |
| **Network isolation** | ✅ Private Link, VNet | ✅ Roda local (se você quiser) |
| **CMK** | ✅ Key Vault | ❌ |
| **Compliance** | FedRAMP, HIPAA, SOC | ❌ |
| **Audit** | ✅ Azure Policy | ❌ |

---

## 3. Diferenças Estratégicas

### Foundry vs Hermes são complementares, não concorrentes

Foundry é uma **plataforma cloud** para construir apps de IA.  
Hermes/Nous são **modelos open-source** + framework de function calling.

```
Foundry = Onde você constrói e deploya
Hermes = O que você pode usar dentro do Foundry (via catálogo)
       = Ou roda localmente (se quiser open-source)
```

### O que Foundry faz que Hermes não faz

| Capacidade | Foundry | Hermes |
|------------|---------|--------|
| Plataforma completa com portal | ✅ | ❌ |
| 1.900+ modelos para escolher | ✅ | ❌ (só Hermes) |
| Serviços gerenciados (Speech, Vision, Language) | ✅ | ❌ |
| RBAC / Network isolation enterprise | ✅ | ❌ |
| Avaliações built-in | ✅ | ❌ |
| Workflows visuais | ✅ | ❌ |
| MCP nativo | ✅ | ❌ |
| Suporte Microsoft (SLA, suporte) | ✅ | ❌ (comunidade) |

### O que Hermes faz que Foundry não faz

| Capacidade | Hermes | Foundry |
|------------|--------|---------|
| Modelo open-source (download gratuito) | ✅ | ❌ |
| Roda localmente (offline, privacidade total) | ✅ | ❌ |
| Código aberto (MIT) | ✅ | ❌ |
| GOAP reasoning (Goal-Oriented Action Planning) | ✅ | ❌ |
| Framework de function calling customizável | ✅ | ⚠️ Via tool catalog |
| Fine-tuning aberto (você controla tudo) | ✅ | ⚠️ Via Foundry |
| Sem dependência de cloud | ✅ | ❌ |

---

## 4. Tabela de equivalência

| Conceito | Foundry | Nous Hermes |
|----------|---------|-------------|
| Propósito | Plataforma de IA enterprise | Modelos open-source + pesquisa |
| Modelo | 1.900+ (catálogo) | Hermes 2/3/4 (Llama-based) |
| Agente | Agent (Responses API) | Hermes Agent (GOAP) |
| Ferramentas | Tool catalog + MCP | Function calling (`@tool`) |
| RAG | Knowledge + Azure AI Search | DIY |
| Function calling | Nativo (API) | ChatML + `<tool_call>` |
| JSON mode | Nativo | Schema validation via Pydantic |
| Planejamento | Workflows | Goal-Oriented Action Planning |
| Portal | ai.azure.com | ❌ (CLI) |
| Custo | PAYG Azure | Grátis (open source) |
| Roda local | ❌ | ✅ |
| Código aberto | ❌ | ✅ MIT |

---

## 5. Quando usar cada um

### Use Foundry quando:

- Precisa de **plataforma completa** com portal, agentes, workflows
- Requer **serviços gerenciados** (Speech, Vision, Language, Content Understanding)
- Precisa de **governança enterprise** (RBAC, compliance)
- Quer **acesso a 1.900+ modelos** incluindo proprietários (GPT, Claude)
- Está estudando para **AI-901**

### Use Hermes / Nous Research quando:

- Quer **modelos open-source** que você pode baixar e fine-tunar
- Precisa rodar **localmente** (offline, privacidade)
- Quer **GOAP reasoning** (planejamento orientado a objetivos)
- Precisa de **function calling customizável** com validação Pydantic
- Quer **código aberto** sem dependência de cloud

### Use ambos juntos:

- **Hermes** está disponível no **catálogo do Foundry** — você pode deployar Hermes como modelo no Foundry e usar com a plataforma
- **Hermes Agent** pode ser executado localmente enquanto o Foundry gerencia os modelos enterprise
- Use **Hermes-Function-Calling** para prototipar localmente, depois migre para o Foundry em produção

# Microsoft Foundry vs CrewAI

**Comparativo componente por componente**  
Julho 2026

---

## 1. Visão Geral

| Dimensão | Microsoft Foundry | CrewAI |
|----------|------------------|--------|
| **Tipo** | Plataforma cloud de IA (PaaS/SaaS) | Framework Python open-source de orquestração multi-agente |
| **Criado por** | Microsoft | CrewAI Inc. |
| **Licenciamento** | Pay-per-use (Azure) | MIT License (open source) + AMP Suite (enterprise pago) |
| **Onde roda** | Cloud Azure (gerenciado) | Local, qualquer cloud, ou AMP Suite |
| **Modelo de entrega** | Portal + SDK + REST APIs | Biblioteca Python (`pip install crewai`) + CLI |
| **Foco** | Plataforma completa: construir, implantar e governar apps de IA | Framework para orquestrar agentes autônomos colaborativos |
| **Modelos** | 1.900+ integrados (catálogo próprio) | BYO (qualquer LLM via API) |
| **Stars GitHub** | ❌ (proprietário) | 56.3k |
| **Certified developers** | ❌ | 100.000+ |
| **Site** | https://ai.azure.com | https://crewai.com |

---

## 2. Comparação Componente por Componente

### 2.1 Filosofia

| Aspecto | Foundry | CrewAI |
|---------|---------|--------|
| **Abordagem** | "Build AI apps and agents" | "Ship multi-agent systems with confidence" |
| **Orquestração** | Workflows visuais + agentes declarativos | Crews (autônomos) + Flows (event-driven) |
| **Setup** | Criar recurso Azure + projeto | `pip install crewai` + `crewai create crew` |
| **Configuração** | Portal visual + SDK | YAML + Python code |
| **Paradigma** | Plataforma gerenciada | Framework flexível |
| **Código** | Fechado | Aberto (MIT) |

### 2.2 Agentes

| Aspecto | Foundry | CrewAI |
|---------|---------|--------|
| **Criação** | Portal (no-code) + SDK (Responses API) | Python + YAML (`agents.yaml`) |
| **Role/Goal/Backstory** | System Instructions | ✅ Role, Goal, Backstory (modelo role-playing) |
| **Tools** | Tool catalog + MCP (nativo) | Tools via Python (`@tool` decorator, integrações) |
| **MCP** | ✅ Nativo | ✅ Suporte MCP |
| **Memória** | Integrada (conversation history) | ✅ Memory (short-term, long-term, entity, contextual) |
| **Guardrails** | Content filters + guardrails | ✅ Guardrails configuráveis |
| **Delegação** | ❌ (agente único) | ✅ Entre agentes do mesmo crew |
| **Colaboração** | Via workflows | ✅ Autônoma (agentes conversam entre si) |
| **Processos** | Workflows visuais | Sequential, Hierarchical, Hybrid |
| **Hosting** | Gerenciado (Microsoft) | Seu ambiente (local, cloud, AMP) |

### 2.3 Crews vs Flows (CrewAI)

CrewAI tem dois conceitos que Foundry não tem exatamente igual:

| Conceito CrewAI | Descrição | Equivalente Foundry |
|-----------------|-----------|-------------------|
| **Crew** | Time de agentes autônomos colaborando | Agent + Workflows (parcial) |
| **Flow** | Workflow event-driven com estado, branching, routing | Workflows (portal) |
| **Process.sequential** | Tarefas executadas em ordem | Sequential workflow |
| **Process.hierarchical** | Manager agent coordena os demais | ❌ Não tem |
| **Process.hybrid** | Mix de sequential + hierarchical | ❌ Não tem |

### 2.4 Modelos

| Aspecto | Foundry | CrewAI |
|---------|---------|--------|
| **Catálogo** | 1.900+ integrados | BYO (qualquer LLM: OpenAI, Anthropic, Ollama, etc.) |
| **Troca de modelo** | Seleção no catálogo | Configuração no `agent.llm` |
| **Modelo local** | ❌ | ✅ Ollama, LM Studio |
| **Modelo cloud** | ✅ Nativo | ✅ OpenAI, Anthropic, Google, Azure, etc. |
| **Fine-tuning** | ✅ Integrado | ❌ (usa modelo como está) |

### 2.5 RAG e Conhecimento

| Aspecto | Foundry | CrewAI |
|---------|---------|--------|
| **Vector store** | ✅ Azure AI Search | ✅ Via tool (chroma, pinecone, etc.) |
| **Knowledge bases** | ✅ Knowledge + Foundry IQ | ✅ Knowledge (docs, PDFs, URLs) |
| **Content Understanding** | ✅ Multi-modal | ❌ (só texto) |
| **Embeddings** | ✅ Modelos Foundry | ✅ Via tool (qualquer provider) |

### 2.6 Serviços Gerenciados

| Aspecto | Foundry | CrewAI |
|---------|---------|--------|
| **Speech-to-text** | ✅ Azure Speech | ❌ |
| **Text-to-speech** | ✅ Azure Speech | ❌ |
| **Vision / OCR** | ✅ Azure Vision | ❌ |
| **NLP (sentimento, entidades)** | ✅ Azure Language | ❌ (via LLM) |
| **Content Safety** | ✅ Content Safety | ❌ |
| **Tradução** | ✅ Azure Translator | ❌ |

### 2.7 Observabilidade

| Aspecto | Foundry | CrewAI (AMP) |
|---------|---------|--------------|
| **Tracing** | ✅ Built-in | ✅ AMP Suite (control plane) |
| **Monitoramento** | ✅ Azure Monitor | ✅ AMP Suite |
| **Avaliações** | ✅ Built-in | ❌ Open source / ✅ AMP |
| **Métricas** | Token, latência, erros | ✅ AMP Suite |
| **Open source** | ❌ | ✅ Basic logging |

### 2.8 Segurança e Governança

| Aspecto | Foundry | CrewAI (AMP) |
|---------|---------|--------------|
| **RBAC** | ✅ Azure RBAC | ✅ AMP Suite |
| **Network isolation** | ✅ Private Link, VNet | ✅ On-premise (AMP) |
| **CMK** | ✅ Key Vault | ✅ AMP Suite |
| **Compliance** | FedRAMP, HIPAA, SOC | ✅ AMP Suite (enterprise) |
| **Audit** | ✅ Azure Policy | ✅ AMP Suite |
| **Open source sem governança** | ❌ | ✅ (você gerencia) |

---

## 3. Diferenças Estratégicas

### Foundry é plataforma; CrewAI é framework

```
Foundry:
  Portal → Agents → Workflows → Deploy → Monitor
  Tudo gerenciado (você configura, Microsoft executa)

CrewAI:
  YAML + Python → Agents + Crews + Flows → Seu ambiente
  Tudo código (você configura E executa)
```

### O que Foundry faz que CrewAI não faz

| Capacidade | Foundry | CrewAI |
|------------|---------|--------|
| Portal visual (no-code) | ✅ | ❌ (só código) |
| 1.900+ modelos integrados | ✅ | ❌ (BYO) |
| Serviços gerenciados (Speech, Vision, Language) | ✅ | ❌ |
| Content Understanding multi-modal | ✅ | ❌ |
| Deploy gerenciado (Microsoft cuida) | ✅ | ❌ (você deploya) |
| RBAC / Network isolation nativos | ✅ | ❌ (só AMP) |
| Avaliações built-in | ✅ | ❌ (só AMP) |
| SLA Microsoft | ✅ | ❌ (comunidade) |

### O que CrewAI faz que Foundry não faz

| Capacidade | CrewAI | Foundry |
|------------|--------|---------|
| Múltiplos agentes colaborando (role-playing) | ✅ | ❌ (agente único) |
| Processo hierárquico (manager coordena) | ✅ | ❌ |
| Agentes delegam tarefas entre si | ✅ | ❌ |
| Código aberto (MIT) | ✅ | ❌ |
| Roda localmente (offline, privacidade) | ✅ | ❌ |
| BYO LLM (qualquer modelo) | ✅ | ⚠️ Catálogo fixo |
| CLI para scaffolding de projetos | ✅ | ❌ (portal + SDK) |
| YAML declarativo para agentes/tarefas | ✅ | ❌ (portal + JSON) |
| 100.000+ certified developers | ✅ | ❌ |
| Flows event-driven com estado | ✅ | ⚠️ Workflows visuais |

---

## 4. Tabela de equivalência

| Conceito | Foundry | CrewAI |
|----------|---------|--------|
| Propósito | Plataforma de IA gerenciada | Framework de orquestração multi-agente |
| Agente | Agent (Responses API) | Agent (role, goal, backstory) |
| Múltiplos agentes | ❌ (um por vez) | ✅ Crew (time de agentes) |
| Workflow | Workflow (portal) | Flow (event-driven, Python) |
| Ferramentas | Tool catalog + MCP | Tools + MCP |
| Memória | Conversation history | Short/long-term/entity/contextual |
| Guardrails | Content filters | Guardrails configuráveis |
| Prompt do sistema | System Instructions | Role + Goal + Backstory |
| Configuração | Portal + SDK | YAML (`agents.yaml`, `tasks.yaml`) + Python |
| Modelos | Catálogo (1.900+) | BYO (qualquer LLM) |
| Deploy | Cloud Azure (gerenciado) | Local, cloud, AMP Suite |
| RAG | Knowledge + Azure AI Search | Knowledge + vector stores |
| Observabilidade | Dashboard + Azure Monitor | AMP Suite (enterprise) |
| Custo | PAYG Azure | Grátis (open source) + AMP (enterprise) |
| Código | ❌ Fechado | ✅ MIT |

---

## 5. Quando usar cada um

### Use Foundry quando:

- Precisa de **plataforma completa gerenciada** (não quer gerenciar infraestrutura)
- Requer **serviços de IA prontos** (Speech, Vision, Language, Content Understanding)
- Precisa de **governança enterprise** (RBAC, network isolation, compliance)
- Quer **portal visual** para criar e monitorar agentes
- O caso de uso é **agente único + ferramentas**
- Está estudando para **AI-901**

### Use CrewAI quando:

- Precisa de **múltiplos agentes colaborando** entre si
- Quer **processos hierárquicos** (manager coordena agentes especialistas)
- Prefere **código aberto** e flexibilidade total
- Quer **rodar localmente** ou em infraestrutura própria
- Precisa de **Flows event-driven** com estado e branching
- Gosta de configurar agentes via **YAML + Python**

### Use ambos juntos:

- **Foundry** como plataforma de modelos e serviços gerenciados (Azure OpenAI, Speech, Vision)
- **CrewAI** como framework de orquestração multi-agente chamando os modelos do Foundry via API
- Exemplo: agente Foundry faz parte de um CrewAI crew como tool especializada

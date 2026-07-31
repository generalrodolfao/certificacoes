# Microsoft Foundry vs LangChain

**Comparativo componente por componente**  
Julho 2026

---

## 1. Visão Geral

| Dimensão | Microsoft Foundry | LangChain |
|----------|------------------|-----------|
| **Tipo** | Plataforma cloud gerenciada (PaaS/SaaS) | Framework open-source (biblioteca Python/JS) |
| **Modelo de entrega** | Portal + SDK + REST APIs | Biblioteca instalável via pip/npm |
| **Provedor** | Microsoft (Azure) | Community + LangChain Inc. |
| **Licenciamento** | Pay-per-use (Azure subscription) | MIT License (gratuito) |
| **Conhecimento necessário** | Baixo-médio (abstrai complexidade) | Médio-alto (requer configuração manual) |
| **Onde roda** | Cloud Azure (gerenciado) | Qualquer lugar (local, cloud, edge) |

---

## 2. Comparação Componente por Componente

### 2.1 Modelos de IA

| Aspecto | Foundry | LangChain |
|---------|---------|-----------|
| **Catálogo** | 1.900+ modelos integrados (Microsoft, OpenAI, Anthropic, Meta, Mistral, etc.) | Não tem catálogo próprio — usa provedores externos via integrações |
| **Descoberta** | Model Catalog no portal com busca, filtros e comparação | Você precisa saber qual modelo usar e configurar manualmente |
| **Deploy** | Gerenciado (seleciona tipo: Global/Regional/Provisioned) | Você gerencia o deploy do modelo separadamente |
| **Fine-tuning** | Integrado ao Foundry | Via provedor terceiro (cada um com sua API) |
| **Troca de modelo** | Mesma API unificada (Responses API) | Troca de provider exige mudança de código |

### 2.2 Agentes

| Aspecto | Foundry | LangChain |
|---------|---------|-----------|
| **Criação** | Portal (no-code) + SDK (code) | Apenas código (Python/JS) |
| **System Instructions** | Campo dedicado no portal + SDK | `SystemMessage` no código |
| **Tools** | Tool catalog integrado + MCP | `@tool` decorator + integrações manuais |
| **MCP** | Suporte nativo (conectar servers MCP) | Requer implementação manual do protocolo |
| **Memória** | Configurável no agente (portal/SDK) | `ConversationBufferMemory` e variantes |
| **Guardrails** | Content filters integrados (input/output/tool calls) | Não tem — precisa de solução externa |
| **Hosting** | Gerenciado (Microsoft executa) | Você hospeda (self-host ou cloud) |
| **Versionamento** | Agent Versions (built-in) | Você gerencia versions no seu código |

### 2.3 Retrieval-Augmented Generation (RAG)

| Aspecto | Foundry | LangChain |
|---------|---------|-----------|
| **Vector Store** | Azure AI Search (integrado) | Várias opções: Chroma, Pinecone, Weaviate, FAISS |
| **Indexação** | Content Understanding + índice automático | `DocumentLoader` → `TextSplitter` → `VectorStore` |
| **Chunking** | Automático (configurável) | Manual (`RecursiveCharacterTextSplitter`) |
| **Embeddings** | Modelos do Foundry integrados | `OpenAIEmbeddings`, `HuggingFaceEmbeddings`, etc. |
| **Retrieval** | Integrado ao agente (tool: knowledge) | `RetrievalQA` chain |
| **Multi-fontes** | Sim (documentos, imagens, áudio, vídeo) | Sim, mas requer configuração manual |

### 2.4 Ferramentas de NLP

| Aspecto | Foundry (Foundry Tools) | LangChain |
|---------|------------------------|-----------|
| **Análise de sentimento** | Azure Language (pronto, REST API) | Precisa chamar API externa via integração |
| **Extração de entidades** | Azure Language (pronto) | Idem |
| **Detecção de PII** | Azure Language (pronto) | Idem |
| **Sumarização** | Azure Language + modelo generativo | Via LLM (prompt engineering) |
| **Tradução** | Azure Translator (pronto) | Integração com APIs de tradução |
| **Speech-to-text** | Azure Speech (pronto) | Não tem — precisa de serviço externo |
| **Text-to-speech** | Azure Speech (pronto) | Não tem — precisa de serviço externo |
| **OCR / Visão** | Azure Vision (pronto) | Não tem — precisa de serviço externo |

### 2.5 Conhecimento e Memória

| Aspecto | Foundry | LangChain |
|---------|---------|-----------|
| **Knowledge bases** | Foundry IQ (multi-fontes) | `VectorStoreRetriever` + documentos |
| **Memória de curto prazo** | Automática (conversation history) | `ConversationBufferMemory` |
| **Memória de longo prazo** | Via vector store (Azure AI Search) | `SummaryMemory`, `VectorStoreMemory` |
| **Ontologia** | Foundry IQ | Não tem |

### 2.6 Workflows e Orquestração

| Aspecto | Foundry | LangChain |
|---------|---------|-----------|
| **Workflows visuais** | Sim (portal, no-code) | Não (apenas código) |
| **Orquestração** | Workflows + agent orchestration | LCEL (LangChain Expression Language) + LangGraph |
| **Paralelismo** | Gerenciado | `RunnableParallel` |
| **Estado** | Gerenciado pelo Foundry | Gerenciado pelo código |
| **Fallback** | Configurável no workflow | `Runnable.with_fallbacks()` |

### 2.7 Observabilidade

| Aspecto | Foundry | LangChain |
|---------|---------|-----------|
| **Tracing** | Built-in (dashboard Foundry) | LangSmith (serviço separado, pago) |
| **Monitoramento** | Azure Monitor (métricas, logs, alertas) | Não tem nativo |
| **Avaliações** | Built-in (evaluations no portal) | LangSmith + código manual |
| **Debugging** | Portal + SDK logs | Print + LangSmith |

### 2.8 Segurança e Governança

| Aspecto | Foundry | LangChain |
|---------|---------|-----------|
| **RBAC** | Azure RBAC (Foundry User, Owner, etc.) | Não tem (você implementa) |
| **Content Safety** | Content Safety integrado + guardrails | Não tem (precisa de serviço externo) |
| **Network isolation** | Private Link, VNet injection, Managed VNet | Não tem (depende do deploy) |
| **CMK** | Customer-managed keys (Azure Key Vault) | Não tem (depende do provedor) |
| **Audit** | Azure Policy, diagnostic logs | Não tem nativo |
| **Compliance** | Certificações Azure (FedRAMP, HIPAA, etc.) | Depende de onde você deploya |

---

## 3. Resumo: Quando usar cada um

### Escolha Foundry quando:

- Você quer **produtividade imediata** sem configurar infraestrutura
- Precisa de **serviços gerenciados** (Speech, Vision, Language) sem integração manual
- Sua organização exige **governança enterprise** (RBAC, network isolation, compliance)
- Você prefere **portal visual** + SDK em vez de só código
- Quer **Content Understanding** para extrair informações de documentos/imagens/áudio/vídeo

### Escolha LangChain quando:

- Precisa de **máxima flexibilidade** para orquestrar qualquer provedor
- Quer rodar **localmente** ou em infraestrutura própria
- Já usa múltiplos provedores de modelo (OpenAI, Anthropic, local) e quer unified interface
- Precisa de **LangGraph** para agentes com grafos de estado complexos
- Quer **código aberto** e comunidade ativa

### Use ambos juntos quando:

- Foundry para **modelos + ferramentas gerenciadas** (Speech, Vision, Language, Content Understanding)
- LangChain para **orquestração fine-grained** (LCEL, LangGraph) em cima dos modelos do Foundry

---

## 4. Tabela de equivalência de conceitos

| Conceito | Foundry | LangChain |
|----------|---------|-----------|
| Provedor de modelo | Model Catalog | `ChatOpenAI`, `ChatAnthropic`, etc. |
| Agente | Agent (portal/SDK) | `AgentExecutor` |
| Prompt do sistema | System Instructions | `SystemMessagePromptTemplate` |
| Ferramenta | Tool (catalog + MCP) | `@tool` / `StructuredTool` |
| Memória | Integrada ao agente | `ConversationBufferMemory` |
| RAG | Knowledge + Azure AI Search | `RetrievalQA` chain |
| Workflow | Workflows (portal) | LCEL `RunnableSequence` |
| Avaliação | Evaluations (built-in) | LangSmith / código manual |
| Tracing | Observability dashboard | LangSmith |
| Vector store | Azure AI Search | Chroma, Pinecone, FAISS, etc. |
| Embeddings | Modelos do Foundry | `OpenAIEmbeddings`, etc. |
| Content Safety | Guardrails + Content Safety | Não tem |
| Speech | Azure Speech (Foundry Tools) | Não tem |
| Visão | Azure Vision (Foundry Tools) | Não tem |

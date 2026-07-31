# Microsoft Foundry vs Amazon Bedrock

**Comparativo componente por componente**  
Julho 2026

---

## 1. Visão Geral

| Dimensão | Microsoft Foundry | Amazon Bedrock |
|----------|------------------|----------------|
| **Tipo** | Plataforma cloud gerenciada (PaaS/SaaS) | Plataforma cloud gerenciada (PaaS) |
| **Cloud provider** | Microsoft Azure | Amazon Web Services (AWS) |
| **Modelo de entrega** | Portal + SDK + REST APIs | AWS Console + SDK + REST APIs |
| **Precificação** | Pay-per-token + capacidade reservada | Pay-per-token + capacidade provisionada |
| **Modelos** | 1.900+ (Microsoft, OpenAI, Anthropic, Meta, Mistral, etc.) | Modelos via Amazon Bedrock (Claude, Llama, Mistral, Cohere, AI21, Amazon Titan) |
| **Agentes** | Sim (nativos, com tools, MCP, guardrails) | Sim (Agents for Bedrock) |
| **Foco principal** | Desenvolvimento de agentes e apps de IA | Modelos foundation + agentes |

---

## 2. Comparação Componente por Componente

### 2.1 Modelos de IA

| Aspecto | Foundry | Bedrock |
|---------|---------|---------|
| **Catálogo** | 1.900+ modelos (Microsoft, OpenAI, Anthropic, Meta, Mistral, Cohere, etc.) | Modelos via marketplace (Claude, Llama, Mistral, Cohere, AI21, Amazon Titan) |
| **Modelos Microsoft** | Sim (Phi, Florence, etc.) | Não |
| **Modelos OpenAI** | Sim (GPT-4o, o3, etc.) | Não |
| **Modelos Anthropic** | Sim (Claude) | Sim (Claude) |
| **Modelos Meta** | Sim (Llama) | Sim (Llama) |
| **Amazon Titan** | Não | Sim (modelos proprietários AWS) |
| **Descoberta** | Model Catalog (portal) | Model catalog (AWS Console) |
| **Deploy** | Global, Regional, Data Zone, Provisioned, Batch, Developer | On-demand, Provisioned Throughput |
| **Fine-tuning** | Integrado ao Foundry | Sim (Bedrock Fine-tuning) |
| **API unificada** | Responses API (v1 estável) | Bedrock Runtime API |

### 2.2 Agentes

| Aspecto | Foundry | Bedrock (Agents for Bedrock) |
|---------|---------|------------------------------|
| **Criação** | Portal + SDK | AWS Console + SDK |
| **System Instructions** | Campo dedicado | Instruções do agente |
| **Tools** | Tool catalog + MCP (nativo) | Action Groups (Lambda functions) |
| **MCP** | Suporte nativo (Model Context Protocol) | Não tem (usa Action Groups com Lambda) |
| **Memória** | Configurável no agente | Memory (conversation history) |
| **Guardrails** | Content filters + guardrails | Guardrails for Bedrock |
| **Hosting** | Gerenciado (Microsoft) | Gerenciado (AWS) |
| **Versionamento** | Agent Versions | Versions + aliases |
| **Código customizado** | Hosted agents (seu código) | Lambda functions nos Action Groups |
| **Workflows** | Workflows (portal visual) | Step Functions (separado) |

### 2.3 RAG (Retrieval-Augmented Generation)

| Aspecto | Foundry | Bedrock |
|---------|---------|---------|
| **Vector store** | Azure AI Search (integrado) | Knowledge Bases for Bedrock |
| **Indexação** | Content Understanding | Knowledge Base (s3 + vector store) |
| **Fontes** | Documentos, imagens, áudio, vídeo | Documentos (S3, web) |
| **Chunking** | Automático (configurável) | Automático (configurável) |
| **Embeddings** | Modelos Foundry | Amazon Titan Embeddings |
| **Retrieval** | Tool: knowledge no agente | RetrieveAndGenerate |
| **Multi-modal** | Sim (texto + imagem + áudio + vídeo) | Limitado (principalmente texto) |

### 2.4 Ferramentas de NLP (Serviços Gerenciados)

| Aspecto | Foundry (Foundry Tools) | Bedrock |
|---------|------------------------|---------|
| **Análise de sentimento** | Azure Language (pronto) | Comprehend (serviço AWS separado) |
| **Extração de entidades** | Azure Language (pronto) | Comprehend |
| **Detecção de PII** | Azure Language (pronto) | Comprehend + Bedrock Guardrails |
| **Sumarização** | Azure Language + modelo generativo | Modelo foundation + prompt |
| **Tradução** | Azure Translator (pronto) | Amazon Translate (separado) |
| **Speech-to-text** | Azure Speech (pronto) | Amazon Transcribe (separado) |
| **Text-to-speech** | Azure Speech (pronto) | Amazon Polly (separado) |
| **OCR / Visão** | Azure Vision (pronto) | Amazon Rekognition / Textract (separados) |
| **Content Safety** | Content Safety (integrado) | Bedrock Guardrails |

**Nota:** No ecossistema AWS, cada funcionalidade de IA é um serviço separado (Comprehend, Transcribe, Polly, Rekognition, Textract). No Foundry, todos estão unificados como **Foundry Tools** sob o mesmo guarda-chuva.

### 2.5 Conhecimento e Memória

| Aspecto | Foundry | Bedrock |
|---------|---------|---------|
| **Knowledge bases** | Foundry IQ (multi-fontes) | Knowledge Bases for Bedrock |
| **Memória do agente** | Integrada (conversation history) | Memory (session-based) |
| **Vector store nativo** | Azure AI Search | OpenSearch Serverless (gerenciado) |
| **Ontologia** | Foundry IQ | Não tem |
| **Multi-fontes** | Sim (docs, imagens, áudio, vídeo) | Documentos (S3, web) |

### 2.6 Workflows e Orquestração

| Aspecto | Foundry | Bedrock |
|---------|---------|---------|
| **Workflows visuais** | Sim (no-code no portal) | Step Functions (serviço separado) |
| **Orquestração de agentes** | Workflows + agent orchestration | Multi-agent collaboration (2026) |
| **Paralelismo** | Gerenciado | Step Functions parallel states |
| **Integração nativa** | Sim (tudo no Foundry) | Requer Step Functions + Lambda |

### 2.7 Observabilidade

| Aspecto | Foundry | Bedrock |
|---------|---------|---------|
| **Tracing** | Built-in (dashboard Foundry) | CloudWatch Logs + X-Ray |
| **Monitoramento** | Azure Monitor | CloudWatch |
| **Avaliações** | Built-in (evaluations) | Model evaluation (Bedrock) |
| **Métricas** | Token consumption, latency, errors | CloudWatch Metrics |
| **Alertas** | Azure Monitor Alerts | CloudWatch Alarms |

### 2.8 Segurança e Governança

| Aspecto | Foundry | Bedrock |
|---------|---------|---------|
| **RBAC** | Azure RBAC (Foundry User, Owner, etc.) | AWS IAM |
| **Content Safety** | Content Safety + guardrails | Bedrock Guardrails |
| **Network isolation** | Private Link, VNet injection, Managed VNet | AWS PrivateLink, VPC |
| **CMK** | Azure Key Vault (customer-managed keys) | AWS KMS |
| **Audit** | Azure Policy, diagnostic logs | AWS CloudTrail |
| **Compliance** | FedRAMP, HIPAA, SOC, ISO | FedRAMP, HIPAA, SOC, ISO |
| **Data residency** | Regional deployment (dados não saem da região) | Regional (escolha da região AWS) |

---

## 3. Diferenças Estratégicas

### Onde Foundry se destaca

| Aspecto | Vantagem Foundry |
|---------|-----------------|
| **Modelos Microsoft + OpenAI** | Acesso nativo a GPT-4o, o3, Phi, Florence no mesmo catálogo |
| **Foundry Tools unificado** | Speech, Language, Vision, Content Understanding tudo integrado — sem precisar de serviços separados |
| **Content Understanding** | Extração multi-modal (documentos, imagens, áudio, vídeo) em um único serviço |
| **MCP nativo** | Model Context Protocol integrado aos agentes sem customização |
| **Portal visual** | Interface mais madura para não-desenvolvedores criarem agentes |
| **Evolução rápida** | Renovação completa (2025-2026): unified resource, Responses API, SDK unificado |

### Onde Bedrock se destaca

| Aspecto | Vantagem Bedrock |
|---------|-----------------|
| **Ecossistema AWS** | Se você já está na AWS, a integração com S3, Lambda, Step Functions é natural |
| **Modelos Amazon Titan** | Modelos proprietários AWS com fine-tuning facilitado |
| **Agents for Bedrock** | Multi-agent collaboration, código customizado via Lambda |
| **Knowledge Bases** | Maturidade em RAG com S3 + OpenSearch |
| **Guardrails** | Content filtering configurável por agente |
| **Preço** | Modelos Titan podem ser mais baratos que OpenAI/Foundry |

---

## 4. Tabela de equivalência de conceitos

| Conceito | Foundry | Bedrock |
|----------|---------|---------|
| Recurso principal | Foundry resource | Bedrock (serviço AWS) |
| Provedor de modelo | Model Catalog (1.900+) | Model catalog (Claude, Llama, Titan, etc.) |
| Agente | Agent (portal/SDK) | Agent for Bedrock |
| Prompt do sistema | System Instructions | Agent instructions |
| Ferramenta | Tool catalog + MCP | Action Group (Lambda) |
| Memória | Integrada ao agente | Memory (session) |
| RAG | Knowledge + Azure AI Search | Knowledge Base (S3 + OpenSearch) |
| Workflow | Workflows (portal) | Step Functions (separado) |
| Avaliação | Evaluations (built-in) | Model evaluation |
| Vector store | Azure AI Search | OpenSearch Serverless |
| Embeddings | Modelos Foundry | Titan Embeddings |
| Guardrails | Content filters + guardrails | Guardrails for Bedrock |
| Speech | Azure Speech (Foundry Tools) | Amazon Transcribe + Polly |
| Visão | Azure Vision (Foundry Tools) | Amazon Rekognition + Textract |
| NLP | Azure Language (Foundry Tools) | Amazon Comprehend |
| Content Safety | Content Safety (Foundry Tools) | Bedrock Guardrails |
| Observabilidade | Foundry dashboard + Azure Monitor | CloudWatch + X-Ray |
| SDK | `azure-ai-projects` (Python) | `boto3` (Python) |

---

## 5. Comparação de custo (visão geral)

| Aspecto | Foundry | Bedrock |
|---------|---------|---------|
| **Modelos (pay-per-token)** | Global Standard: pago por token | On-demand: pago por token |
| **Capacidade reservada** | Global/Regional Provisioned (hora) | Provisioned Throughput (hora) |
| **Batch** | Global Batch (preço reduzido) | Batch inference |
| **Serviços adicionais** | Inclusos no Foundry Tools | Serviços AWS separados (custam extra) |
| **Free tier** | Conta Azure gratuita ($200 créditos) | AWS Free Tier (limites por serviço) |
| **Treinamento/fine-tuning** | Pago por hora de compute | Pago por hora de treino |

---

## 6. Quando usar cada um

### Escolha Foundry quando:

- Seu ecossistema é **Azure / Microsoft 365**
- Precisa de **serviços unificados** (não quer gerenciar 5 serviços AWS separados para Speech + Vision + NLP)
- Quer **modelos OpenAI** (GPT-4o, o3) + **modelos Microsoft** (Phi) no mesmo lugar
- Precisa de **Content Understanding** para extrair dados de múltiplos formatos de mídia
- Valoriza **portal visual** para criação rápida de agentes
- Estuda para **AI-901** (Foundry é 55-60% da prova)

### Escolha Bedrock quando:

- Seu ecossistema é **AWS**
- Precisa de **modelos Amazon Titan** para fine-tuning econômico
- Já investe em **Lambda + Step Functions** para orquestração
- Quer **multi-agent collaboration** com agentes especializados
- Precisa de integração direta com **S3, DynamoDB, OpenSearch**

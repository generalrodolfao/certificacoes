# AI-102 — Azure AI Engineer Associate — Resumo Rápido

## Visão Geral da Prova

| Item | Detalhe |
|------|---------|
| **Domínios** (6) | Plan/Prep (15–20%) → Content Mod (10–15%) → Vision (15–20%) → NLP (20–25%) → Search (15–20%) → GenAI (15–20%) |
| **Nota de corte** | 700 / 1000 |
| **Tempo** | 100 min (~50 questões) |
| **Formato** | múltipla escolha, case study, drag-and-drop, hot area |

---

## Azure AI Services / Foundry Tools

| Serviço | Tipo | Uso Principal |
|---------|------|--------------|
| **Azure AI Foundry** | Portal | Hub unificado: gerenciar projetos, modelos, deployments, avaliação |
| **Azure OpenAI** | Modelo | GPT-4o, GPT-4, o1, DALL-E, Embeddings (text-embedding-3-*) |
| **AI Vision** | Cognitivo | Image Analysis 4.0, OCR, Custom Vision, Face, Video Indexer |
| **AI Language** | Cognitivo | Sentiment, NER, PII, QnA, Summarization, Conversation Analysis |
| **AI Speech** | Cognitivo | STT, TTS, Translation, Custom Speech, Speaker Recognition |
| **AI Translator** | Cognitivo | Text-to-text translation, Document Translation, Custom Translator |
| **AI Search** | Pesquisa | Search index + vector search + semantic rank + skillsets |
| **Content Safety** | Moderação | Text/Image moderation, prompt shields, groundedness |
| **Content Understanding** | Extração | Document extraction → field splitting (treinado com poucos exemplos) |
| **Document Intelligence** | Cognitivo | Layout, Read, Invoice, Receipt, ID, Contract — pré-built models |
| **AI Agent Service** | Agentes | Orquestração multi-agente, knowledge sources, tool calling |

---

## Foundry — Arquitetura

```
Azure AI Foundry
└── Projeto (Hub + Project)
    ├── Modelos (catalog / fine-tune)
    ├── Deployments (serverless, provisioned throughput)
    │   ├── Global Standard  (multi-region, mais barato)
    │   ├── Data Zone       (mesma região, controle de dados)
    │   └── Provisioned     (reservado, throughput fixo, mínimo PTU)
    ├── Connections (AI Services, AI Search, Storage, etc.)
    ├── Content Safety (guardrails por deployment)
    └── Evaluation flows
```

- **Model Catalog**: OpenAI, Meta (Llama), Mistral, Cohere, etc.
- **Deployment types**: Global Standard (latência baixa), Data Zone (residência), Provisioned Throughput (SLAs)
- **Connections**: gerenciadas via Microsoft Entra ID + RBAC + Key Vault

---

## Content Safety — Guardrails

| Tipo | Descrição |
|------|-----------|
| **Prompt shields** | Detecta jailbreak e injection no input |
| **Grounding** | Verifica se resposta está baseada nas fontes (RAG) |
| **Protected material** | Bloqueia texto/código com copyright |
| **Custom categories** | Filtros definidos pelo cliente |

### Severity Levels

```
0 - Safe
2 - Low
4 - Medium
6 - High
```

- Configurável por deployment no Foundry (ex.: rejeitar ≥4)

---

## Responsible AI — 6 Princípios

| Princípio | Engenharia |
|-----------|------------|
| **Fairness** | Avaliar viés com Fairlearn / interpretabilidade |
| **Reliability & Safety** | Content Safety, adversarial testing (red teaming) |
| **Privacy & Security** | PII detection, encryption in transit/at rest, Entra ID |
| **Inclusiveness** | Accessibility (Cognitive Services), suporte multilíngue |
| **Transparency** | Notas de impacto (impact assessments), documentação do modelo |
| **Accountability** | Audit logs, responsible AI dashboard, error tracking |

---

## Computer Vision APIs

| API | Descrição | SDK |
|-----|-----------|-----|
| **Image Analysis 4.0** | Caption, tags, objects, people, smart crops, dense captions | `azure-ai-vision` |
| **OCR (Read)** | Digitalização de texto impresso/manuscrito, páginas | `azure-ai-vision` |
| **Custom Vision** | Classificação + detecção com treino próprio (tradicional) | `azure-cognitiveservices-vision-customvision` |
| **Face API** | Detecção, verificação, identificação (sem emoção/permissão) | `azure-ai-vision` |
| **Video Indexer** | Análise de vídeo (transcrição, faces, OCR, cenas) | REST |

---

## NLP APIs

| Serviço | Recurso | Método |
|---------|---------|--------|
| **Language** | Sentiment, NER, PII, Summarization, Entity Linking | `Azure.AI.TextAnalytics` (.NET) / `azure-ai-textanalytics` (Python) |
| **Translator** | Text translation (<= 50k chars), Document Translation | REST + `azure-ai-translation-text` |
| **Speech** | STT, TTS, Intent, Translation, Custom Speech | `azure-cognitiveservices-speech` |
| **Custom Text Classification** | Modelo customizado — single/multi-label | Language Studio / REST |

---

## Azure AI Search

```
Index → Skillset → Indexer
  ↑                          ↓
Source → Enrichment (AI) → Search Index → Queries
                                    ↓
                            Vector Search (text-embedding-3-*)
                            + Hybrid (keyword + vector)
                            + Semantic Rank (rerank)
```

- **Index**: schema com fields, analyzers, vector configs
- **Skillset**: pipeline de enriquecimento (OCR, NER, translation, custom skill)
- **Indexer**: conecta source → skillset → index
- **Vector search**: similaridade com embeddings (cosine, dotProduct, euclidean)
- **Semantic rank**: reranking com L2 (deep learning)
- **Filters**: OData filter expressions, facets, scoring profiles

---

## Content Understanding / Document Intelligence

| Recurso | Descrição |
|---------|-----------|
| **Doc Intelligence** | Pré-built models (Layout, Read, Invoice, Receipt, ID, Contract, Health Insurance) + Custom Extraction |
| **Content Understanding** | Document splitting + field extraction configurado por prompt. Usa GPT-4 para extrair. Treinamento few-shot. Publish como API. |

**Doc Intelligence vs Content Understanding:**
- Doc Intelligence: extração estruturada tradicional (campos fixos, confidence score)
- Content Understanding: extração flexível baseada em modelo de linguagem (prompt-based, treinável)

---

## Agent — Foundry Agent Service

```
Instrução (system prompt) + Tools + Knowledge sources → Agent
```

- **Tools**: Function calling, Code Interpreter, OpenAPI specs
- **Knowledge sources**: Azure AI Search index, Blob Storage, uploaded files
- **Orquestração**: multi-agente (supervisor + workers)
- **Deploy**: como API gerenciada no Foundry

---

## RAG Pattern

```
[Documentos] → Chunking → Embedding (text-embedding-3-small/large)
                              ↓
                        AI Search Index (vector + keyword)
                              ↓
[Prompt] → Search → Top-K chunks → Context + System + User → LLM
                              ↓
                         Response (com grounding)
```

- **Grounding**: LLM usa apenas o contexto do search para responder
- **Guardrails**: prompt shields + groundedness detection
- **Chunking**: títulos preservados, overlap, max tokens 512–1024

---

## SDK Packages (Python)

| SDK | Pacote (pip) | Namespace |
|-----|-------------|-----------|
| **Vision (Image Analysis)** | `azure-ai-vision` | `azure.ai.vision` |
| **Language** | `azure-ai-textanalytics` | `azure.ai.textanalytics` |
| **Speech** | `azure-cognitiveservices-speech` | `azure.cognitiveservices.speech` |
| **Translator** | `azure-ai-translation-text` | `azure.ai.translation.text` |
| **OpenAI** | `openai` (>=1.0) | `openai` |
| **AI Search** | `azure-search-documents` | `azure.search.documents` |
| **Document Intelligence** | `azure-ai-documentintelligence` (>=1.0) | `azure.ai.documentintelligence` |
| **Content Safety** | `azure-ai-contentsafety` | `azure.ai.contentsafety` |
| **Identity** | `azure-identity` | `azure.identity` |
| **Storage Blob** | `azure-storage-blob` | `azure.storage.blob` |
| **Content Understanding** | Preview (REST + SDK preview) | `azure.ai.contentunderstanding` |

### Azure OpenAI vs `openai` (>=1.0)

```python
from openai import AzureOpenAI  # azure-specific
client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_KEY"),
    api_version="2025-01-01-preview",
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")
)
```

---

## Comandos Úteis (CLI)

```bash
# Listar AI Services
az cognitiveservices account list --output table

# Criar AI Service
az cognitiveservices account create --name <name> --resource-group <rg> \
  --kind CognitiveServices --sku S0 --location eastus

# Deploy Azure OpenAI
az cognitiveservices account deployment create --name <account> \
  --deployment-name gpt-4o --model-name gpt-4o --model-version "2024-11-20"

# AI Search
az search service create --name <name> --resource-group <rg> --sku basic

# Listar deployments Foundry
az rest --method get --url "https://management.azure.com/subscriptions/{sub}/resourceGroups/{rg}/providers/Microsoft.CognitiveServices/accounts/{name}/deployments?api-version=2024-10-01"
```

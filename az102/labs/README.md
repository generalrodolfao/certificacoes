# AI-102 — Laboratórios Python

Exemplos práticos para a certificação **Azure AI Engineer Associate (AI-102)**.

## Pré-requisitos

- Python 3.10+
- Conta Azure com os serviços provisionados
- Variáveis de ambiente configuradas (ou arquivo `.env`)

## Instalação

```bash
pip install -r requirements.txt
```

## Variáveis de Ambiente

Crie um arquivo `.env` ou exporte as variáveis:

```bash
# Azur e AI Vision (Image Analysis)
export VISION_ENDPOINT="https://<nome>.cognitiveservices.azure.com"
export VISION_KEY="<chave>"

# Azure AI Language
export LANGUAGE_ENDPOINT="https://<nome>.cognitiveservices.azure.com"
export LANGUAGE_KEY="<chave>"

# Azure AI Speech
export SPEECH_KEY="<chave>"
export SPEECH_REGION="eastus"

# Content Understanding (preview)
export CONTENT_UNDERSTANDING_ENDPOINT="https://<nome>.cognitiveservices.azure.com"
export CONTENT_UNDERSTANDING_KEY="<chave>"

# Azure AI Search
export SEARCH_SERVICE_ENDPOINT="https://<nome>.search.windows.net"
export SEARCH_ADMIN_KEY="<chave>"

# Azure OpenAI (para RAG)
export AZURE_OPENAI_ENDPOINT="https://<nome>.openai.azure.com"
export AZURE_OPENAI_KEY="<chave>"
export AZURE_OPENAI_VERSION="2025-01-01-preview"
export AZURE_OPENAI_CHAT_DEPLOYMENT="gpt-4o"
export AZURE_EMBEDDING_DEPLOYMENT="text-embedding-3-small"
```

## Laboratórios

| Arquivo | Descrição | SDK |
|---------|-----------|-----|
| `vision-analyze.py` | Análise de imagem (caption, tags, objetos, pessoas) | `azure-ai-vision` |
| `vision-ocr.py` | OCR — extração de texto de imagens | `azure-ai-vision` |
| `language-sentiment.py` | Sentiment, NER e PII com Language | `azure-ai-textanalytics` |
| `speech-stt.py` | Speech-to-text (microfone e arquivo) | `azure-cognitiveservices-speech` |
| `content-understanding.py` | Extração de campos de documentos | REST API |
| `ai-search-index.py` | Criar índice, upload de docs, search full-text + filtros | `azure-search-documents` |
| `agent-rag.py` | Pipeline RAG: search → embedding → GPT-4o | `openai` + `azure-search-documents` |

## Execução

```bash
python labs/vision-analyze.py
python labs/vision-ocr.py
python labs/language-sentiment.py
python labs/speech-stt.py
python labs/ai-search-index.py
python labs/agent-rag.py
python labs/content-understanding.py
```

## Referência

- [AI-102 exam page](https://learn.microsoft.com/en-us/certifications/exams/ai-102)
- [Azure AI Foundry](https://ai.azure.com)
- [SDK Docs](https://learn.microsoft.com/en-us/python/api/)

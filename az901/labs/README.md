# AI-901 — Laboratórios de SDK (Python)

Estes arquivos são exemplos de referência para os tópicos práticos da certificação **Microsoft Azure AI-901 (AI Foundry)**.

## Pré-requisitos

- Assinatura do Azure com um **hub/projeto do AI Foundry** criado
- Recursos de IA implantados (Azure OpenAI, Language, Speech, Content Understanding)
- Python 3.10+

## Pacotes necessários

```bash
pip install azure-ai-projects
pip install azure-ai-textanalytics
pip install azure-ai-contentunderstanding
pip install azure-cognitiveservices-speech
pip install openai
pip install azure-identity
pip install python-dotenv
```

## Configuração

Crie um arquivo `.env` na raiz deste diretório:

```env
AZURE_FOUNDRY_CONNECTION_STRING=<sua-connection-string>
LANGUAGE_ENDPOINT=<seu-endpoint-language>
LANGUAGE_KEY=<sua-chave-language>
SPEECH_KEY=<sua-chave-speech>
SPEECH_REGION=<sua-regiao>
CONTENT_UNDERSTANDING_ENDPOINT=<seu-endpoint-cu>
AZURE_OPENAI_ENDPOINT=<seu-endpoint-openai>
AZURE_OPENAI_KEY=<sua-chave-openai>
```

## Como usar

```bash
python labs/chat-client.py
python labs/agent-client.py
python labs/text-analysis.py
python labs/speech-stt.py
python labs/content-understanding.py
python labs/multimodal-prompt.py
```

> ⚠️ Os exemplos usam placeholders. Substitua pelas credenciais reais do seu recurso Azure.

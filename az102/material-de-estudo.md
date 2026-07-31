# Guia de Estudo — Microsoft AI-102 (Azure AI Engineer Associate)

> **Aviso:** Esta certificação foi **aposentada (retired)** em 2025. O conteúdo continua relevante para aprendizado e preparação para exames mais recentes como AI-051, AI-050 e AI-300.

- **Nível:** Intermediário
- **Tempo de prova:** 100 minutos
- **Idiomas disponíveis:** Inglês, Japonês, Chinês, Coreano, Alemão, Francês, Espanhol, **Português (Brasil)**
- **Peso por domínio:**
  - Domínio 1: 15–20% | Domínio 2: 15–20% | Domínio 3: 15–20%
  - Domínio 4: 15–20% | Domínio 5: 15–20% | Domínio 6: 10–15%

---

## 1. Visão Geral dos Azure AI Services

Os Azure AI Services (agora chamados **Foundry Tools**) são APIs pré-construídas que permitem adicionar capacidades cognitivas a aplicações sem necessidade de conhecimento profundo em IA/ML.

### 1.1 Principais Serviços

| Serviço | Função | Categoria |
|---|---|---|
| **Azure OpenAI** | Modelos GPT-4o, DALL-E, Whisper, embeddings | Generativa |
| **Vision** | Análise de imagens, OCR, descrição, legendas | Visão |
| **Language** | Análise de texto, PII, NER, sumarização, CLU | NLP |
| **Speech** | Texto-para-fala, fala-para-texto, tradução de fala | Fala |
| **Translator** | Tradução de texto entre 100+ idiomas | Tradução |
| **Document Intelligence** | Extração de dados de documentos (faturas, contratos) | Mineração |
| **Content Understanding** | Análise multimodal (docs, imagens, áudio, vídeo) | Compreensão |
| **Content Safety** | Moderação de texto e imagem, detecção de jailbreak | Segurança |
| **Azure AI Search** | Busca全文, vetorial e híbrida com enriquecimento de IA | Busca |
| **Custom Vision** | Classificação e detecção de objetos personalizada | Visão |

### 1.2 Camadas de Preço

- **F0 (Free):** 20 chamadas/min, 5K chamadas/mês — ideal para testes
- **S0–S3 (Standard):** Rateio por transação, sem limite fixo
- Custo baseado em: número de transações, tipo de recurso, região

### 1.3 Autenticação e Segurança

- **Chave de assinatura (Key):** Header `Ocp-Apim-Subscription-Key`
- **Microsoft Entra ID (RBAC):** Roles como `Cognitive Services User`, `Cognitive Services Contributor`
- **Token de acesso:** Via `CognitiveServicesTokenProvider` (Entra)
- **Redes Virtuais:** Isolamento com service endpoints / private endpoints
- **Azure Policy:** Aplicar regras de governança (ex.: restringir SKU, regiões permitidas)

```python
# Autenticação via chave
from azure.ai.textanalytics import TextAnalyticsClient
from azure.core.credentials import AzureKeyCredential

endpoint = "https://<nome>.cognitiveservices.azure.com/"
credential = AzureKeyCredential("<chave>")
client = TextAnalyticsClient(endpoint, credential)
```

---

## 2. Governança e Monitoramento

### 2.1 Monitoramento com Azure Monitor

- **Métricas:** Latência, chamadas/min, erros (4xx/5xx), taxa de limitação (429)
- **Alertas:** Configurar para disparar quando taxa de erros > 5%
- **Diagnostic Settings:** Enviar logs para Log Analytics, Storage Account ou Event Hub

### 2.2 Diagnóstico de Problemas Comuns

| Código | Significado | Ação |
|---|---|---|
| 401 | Chave inválida/expirada | Renovar chave no portal |
| 403 | Quota excedida ou acesso negado | Solicitar aumento de quota |
| 429 | Rate limit excedido | Implementar retry com backoff exponencial |
| 500 | Erro interno do servidor | Tentar novamente após alguns segundos |

### 2.3 Custo e Dimensionamento

- Usar camada **Free** para POC e desenvolvimento
- **Commitment tiers:** Reservar capacidade por 1 mês para desconto de até 40%
- **Cost Management + Billing** no portal para monitorar gastos por resource group

---

## 3. Responsible AI (IA Responsável)

### 3.1 Princípios da Microsoft

1. **Fairness (Imparcialidade):** Modelos não devem discriminar por gênero, raça, etc.
2. **Reliability & Safety:** Sistemas devem funcionar de forma confiável e segura
3. **Privacy & Security:** Dados dos usuários devem ser protegidos
4. **Inclusiveness:** Soluções devem atender pessoas com deficiência
5. **Transparency:** Usuários devem saber que estão interagindo com IA
6. **Accountability:** Responsabilidade humana sobre decisões da IA

### 3.2 Azure AI Content Safety

```python
from azure.ai.contentsafety import ContentSafetyClient
from azure.ai.contentsafety.models import AnalyzeTextOptions
from azure.core.credentials import AzureKeyCredential

client = ContentSafetyClient(endpoint, AzureKeyCredential(key))

request = AnalyzeTextOptions(text="Texto a ser analisado")
response = client.analyze_text(request)

for category in response.categories_analysis:
    print(f"{category.category}: {category.severity}")
```

- **Categorias de dano:** Hate, Sexual, Self-Harm, Violence
- **Severidade:** 0 (seguro) a 7 (altamente prejudicial)
- **Prompt Shields:** Detecção de jailbreak e injeção de prompt
- **Protected Material:** Detecta texto/código protegido por copyright
- **Groundedness Detection:** Verifica se respostas do LLM são factuais

### 3.3 Ferramentas de IA Responsável

- **Fairlearn:** Avaliar fairness de modelos
- **InterpretML:** Explicabilidade de modelos
- **Error Analysis:** Identificar cohorts onde o modelo erra mais
- **Content Safety Studio:** https://contentsafety.cognitive.azure.com

---

## 4. Implementação de Soluções Generativas de IA

### 4.1 Microsoft Foundry (antigo AI Studio / AI Foundry)

**Foundry** é a plataforma unificada para construir, testar e implantar soluções de IA generativa. Substitui o Azure AI Studio clássico.

**Componentes principais:**
- **Foundry resource:** Recurso único que consolida hub + projetos + serviços
- **Projects:** Contêm agentes, modelos e ferramentas com RBAC unificado
- **Model Catalog:** 1.900+ modelos (OpenAI, Meta, Anthropic, DeepSeek, etc.)
- **Playgrounds:** Ambiente interativo para testar modelos e agentes

```python
# Cliente unificado do Foundry (SDK azure-ai-projects 2.x)
from azure.ai.projects import AIProjectClient

client = AIProjectClient.from_connection_string(
    conn_str="<endpoint-do-projeto>",
    credential=credential
)
```

### 4.2 Modelos no Foundry

| Modelo | Provedor | Casos de Uso |
|---|---|---|
| GPT-4o | OpenAI | Chat, visão, raciocínio multimodal |
| GPT-4o mini | OpenAI | Chat de baixo custo |
| o1 / o3 | OpenAI | Raciocínio complexo |
| DALL-E 3 | OpenAI | Geração de imagens |
| Llama 3.x | Meta | Chat, código |
| DeepSeek | DeepSeek | Raciocínio, código |
| Whisper | OpenAI | Transcrição de áudio |
| Text Embedding | OpenAI | Embeddings para RAG |

### 4.3 Engenharia de Prompt

Técnicas essenciais para a prova:

- **System Message:** Define persona, tom, regras (ex.: "Você é um assistente jurídico")
- **Few-shot:** Exemplos no prompt para guiar o formato da resposta
- **Chain-of-Thought (CoT):** "Pense passo a passo" para melhorar raciocínio
- **Temperature:** 0.0 (determinístico) a 2.0 (criativo). Para fatos, use próx. a 0
- **Top-p (nucleus sampling):** Probabilidade cumulativa. 0.1 = foco em tokens mais prováveis
- **Max tokens:** Limitar tamanho da resposta
- **Stop sequences:** Strings que interrompem a geração

```python
from openai import AzureOpenAI

client = AzureOpenAI(
    azure_endpoint="https://<resource>.openai.azure.com/",
    api_key="<chave>",
    api_version="2024-10-21"
)

response = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "system", "content": "Você é um especialista em marketing digital."},
        {"role": "user", "content": "Crie 3 ideias de post para LinkedIn sobre IA."}
    ],
    temperature=0.7,
    max_tokens=500
)
print(response.choices[0].message.content)
```

### 4.4 RAG (Retrieval-Augmented Generation)

Arquitetura que combina busca + geração para respostas baseadas em fontes confidenciais.

**Fluxo RAG:**
1. **Ingestão:** Documentos → chunking → embedding → armazenamento vetorial
2. **Consulta:** Usuário pergunta → embedding da query → busca por similaridade
3. **Geração:** Contexto recuperado + pergunta → LLM → resposta com citação

```python
# Exemplo de RAG com Azure AI Search + OpenAI
from azure.core.credentials import AzureKeyCredential
from azure.search.documents import SearchClient
import openai

search_client = SearchClient(
    endpoint="https://<service>.search.windows.net",
    index_name="meu-index",
    credential=AzureKeyCredential("<chave>")
)

# Passo 1: Buscar documentos relevantes
results = search_client.search(query="política de privacidade", top=3)
contexto = "\n".join([doc["content"] for doc in results])

# Passo 2: Gerar resposta com contexto
response = openai.ChatCompletion.create(
    model="gpt-4o",
    messages=[
        {"role": "system", "content": "Responda com base no contexto fornecido."},
        {"role": "user", "content": f"Contexto:\n{contexto}\n\nPergunta: Qual é a política?"}
    ]
)
```

### 4.5 Content Safety em Soluções Generativas

- **Content filters:** Aplicados por padrão no Foundry (4 níveis de severidade)
- **Custom content filters:** Criar filtros específicos para o domínio
- **Detection methods:** Texto, imagem, multimodal
- **Groundedness + Protected Material** para respostas de LLM

---

## 5. Implementação de Soluções com Agentes

### 5.1 Conceitos de Agentes

Um **agente** no Foundry combina: **Modelo** + **Instruções** + **Ferramentas (tools)** .

**Tipos de agente:**

| Tipo | Descrição | Quando usar |
|---|---|---|
| **Prompt Agent** | Definido por prompt/config, runtime gerenciado | Início rápido, ferramentas internas |
| **Hosted Agent** | Código próprio (LangGraph, OpenAI SDK, custom) em container | Lógica personalizada, multi-agentes |
| **Responses API** | Chamada direta aos modelos + tools do Foundry | Quando já tem runtime próprio |

### 5.2 Ferramentas (Tools) do Foundry

| Tool | Função |
|---|---|
| **File Search** | Busca em arquivos enviados ao agente |
| **Code Interpreter** | Executa código Python em sandbox |
| **Web Search** | Busca na web (Bing) |
| **Memory** | Persistência de contexto entre conversas |
| **MCP Servers** | Model Context Protocol — ferramentas externas padronizadas |
| **Azure AI Search** | RAG sobre índices próprios |
| **Function Calling** | Chamada de funções customizadas via JSON schema |
| **SharePoint** | Acesso a documentos do SharePoint |
| **WorkIQ** | Automação de workflows |
| **Fabric IQ** | Consultas ao Microsoft Fabric |

### 5.3 MCP (Model Context Protocol)

Protocolo aberto que padroniza como agentes se conectam a ferramentas externas.

- **Servidores MCP:** Expõem ferramentas via endpoint padronizado
- **Autenticação:** Key-based, Entra ID (managed identity) ou OAuth (OBO)
- **Toolbox:** Conjunto curado de MCP tools gerenciado centralmente
- **Exemplo:** Azure DevOps MCP Server para agentes acessarem boards e PRs

### 5.4 Function Calling

```python
# Definição da ferramenta (function calling)
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Obtém a previsão do tempo para uma cidade",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string", "description": "Nome da cidade"},
                    "unit": {"type": "string", "enum": ["celsius", "fahrenheit"]}
                },
                "required": ["city"]
            }
        }
    }
]

response = client.chat.completions.create(
    model="gpt-4o",
    messages=[{"role": "user", "content": "Qual a temperatura em São Paulo?"}],
    tools=tools,
    tool_choice="auto"
)
```

### 5.5 Conhecimento e Memória

- **Knowledge:** Arquivos carregados no agente (PDFs, textos) para RAG
- **Memory:** Armazenamento de histórico de conversas (Cosmos DB ou managed)
- **Agent identity:** Cada agente pode ter identidade Entra dedicada para acessar recursos

### 5.6 Ciclo de Vida do Agente

1. **Criar:** Portal ou SDK com instruções + tools
2. **Testar:** Playground do Foundry ou localmente
3. **Rastrear:** Tracing com Application Insights
4. **Avaliar:** Métricas de qualidade e regressão
5. **Otimizar:** Agent optimizer (melhora automática de instruções)
6. **Publicar:** Versão estável com endpoint gerenciado
7. **Monitorar:** Dashboards de performance e confiabilidade
8. **Compartilhar:** Teams, M365 Copilot, Entra Agent Registry

---

## 6. Implementação de Soluções de Visão Computacional

### 6.1 Azure Vision (Image Analysis 4.0)

**Funcionalidades principais:**

| Recurso | Descrição |
|---|---|
| **Captioning** | Gera descrição da imagem |
| **Dense Captions** | Legendas para cada região da imagem |
| **Tagging** | Lista de tags relevantes |
| **OCR (Read)** | Extração de texto impresso e manuscrito |
| **Object Detection** | Detecta e localiza objetos (bounding boxes) |
| **People Detection** | Detecta pessoas na imagem |
| **Smart Crops** | Corte inteligente mantendo conteúdo relevante |
| **Background Removal** | Remove fundo da imagem |

```python
from azure.ai.vision.imageanalysis import ImageAnalysisClient
from azure.ai.vision.imageanalysis.models import VisualFeatures
from azure.core.credentials import AzureKeyCredential

client = ImageAnalysisClient(
    endpoint="https://<resource>.cognitiveservices.azure.com/",
    credential=AzureKeyCredential("<chave>")
)

with open("foto.jpg", "rb") as f:
    image_data = f.read()

result = client.analyze(
    image_data=image_data,
    visual_features=[
        VisualFeatures.CAPTION,
        VisualFeatures.TAGS,
        VisualFeatures.READ
    ]
)

print(f"Legenda: {result.caption.text}")
for tag in result.tags:
    print(f"{tag.name} ({tag.confidence:.2%})")
```

### 6.2 OCR — Leitura de Texto

- **API `Read`:** Extrai texto de imagens e PDFs (até 2.000 páginas)
- Retorna: texto, bounding boxes, nível de confiança, hierarquia (página → linha → palavra)
- Suporta impresso e manuscrito
- Modelo **prebuilt-read** no Document Intelligence para OCR em documentos

### 6.3 Custom Vision

**Dois tipos de modelo:**

| Tipo | Descrição |
|---|---|
| **Classification** | Atribui um ou mais rótulos à imagem inteira |
| **Object Detection** | Detecta objetos e suas coordenadas na imagem |

- **Portal:** https://customvision.ai
- **Exportação:** TensorFlow, ONNX, CoreML para execução offline
- **Domínios:** Geral, Alimentos, Paisagens, Compras (otimizados por tipo)

```python
from azure.cognitiveservices.vision.customvision.training import CustomVisionTrainingClient
from azure.cognitiveservices.vision.customvision.prediction import CustomVisionPredictionClient

trainer = CustomVisionTrainingClient("<endpoint>", AzureKeyCredential("<key>"))
project = trainer.create_project("Classificador de Produtos")
```

### 6.4 Face

- **Face Detection:** Detecta rostos com atributos (idade, emoção, óculos, maquiagem)
- **Face Recognition:** Identificar (1:N) e verificar (1:1)
- **Face Liveness:** Detecta tentativas de fraude (fotos, máscaras, vídeos)
- **Limitação:** Microsoft descontinuou Face API para uso geral — requer aprovação
- **Azure AI Face:** Disponível no Content Understanding para person identification

### 6.5 Espaços Reservados (Video Indexer)

- Extrai insights de vídeos: transcrição, rostos, objetos, cenas, sentimentos
- Integração com Azure Media Services
- APIs para indexação e busca em conteúdo de vídeo

---

## 7. Implementação de Soluções de Processamento de Linguagem Natural

### 7.1 Azure Language Service

**Capacidades principais:**

| Recurso | Descrição |
|---|---|
| **Named Entity Recognition (NER)** | Extrai entidades (pessoas, locais, datas) |
| **PII Detection** | Detecta e redige dados pessoais (CPF, RG, cartão) |
| **Sentiment Analysis** | Sentimento por frase/documento (positivo/negativo/neutro) |
| **Key Phrase Extraction** | Extrai frases-chave |
| **Language Detection** | Detecta idioma do texto |
| **Entity Linking** | Liga entidades a knowledge bases (Wikipedia) |
| **Summarization** | Sumarização extrativa e abstrativa |
| **Conversational Language Understanding (CLU)** | Intenções + entidades para chatbots |

```python
from azure.ai.textanalytics import TextAnalyticsClient

documents = [
    "O evento será em São Paulo no dia 15 de março.",
    "Liguei para o suporte e fui muito bem atendido."
]

# NER + Sentiment
result_ner = client.recognize_entities(documents)
result_sent = client.analyze_sentiment(documents)

for doc in result_ner:
    for entity in doc.entities:
        print(f"{entity.text}: {entity.category} ({entity.confidence_score:.2%})")

for doc in result_sent:
    print(f"Sentimento: {doc.sentiment} | Score: {doc.confidence_scores}")
```

### 7.2 PII Detection

```python
response = client.recognize_pii_entities(
    documents=["Meu CPF é 123.456.789-00 e meu email é joao@email.com"]
)

for doc in response:
    for entity in doc.entities:
        print(f"Redigido: {entity.redacted_text}")
        print(f"Tipo: {entity.category} | Texto: {entity.text}")
```

### 7.3 Conversational Language Understanding (CLU)

- Substitui o LUIS (aposentado)
- Define **intents** (ex: `BookFlight`, `CancelOrder`) e **entities** (ex: `Location`, `Date`)
- Treina modelos personalizados com seus próprios dados
- Suporta **orchestration** entre múltiplos projetos CLU e QnA

```python
from azure.ai.language.conversations import ConversationAnalysisClient

client = ConversationAnalysisClient(
    endpoint=endpoint,
    credential=AzureKeyCredential(key)
)

response = client.analyze_conversation(
    task={
        "kind": "Conversation",
        "analysisInput": {
            "conversationItem": {
                "id": "1",
                "text": "Quero reservar um voo para Recife amanhã",
                "modality": "text"
            }
        },
        "parameters": {
            "projectName": "meu-bot",
            "deploymentName": "production"
        }
    }
)

print(f"Intent: {response['result']['prediction']['topIntent']}")
```

### 7.4 Translation (Azure Translator)

- Tradução de texto entre 100+ idiomas
- **Document Translation:** Traduz documentos preservando formatação
- **Custom Translator:** Treina modelos com glossários/paralelos próprios
- **Detect:** Detecta idioma automaticamente

```python
import requests, json

path = "https://api.cognitive.microsofttranslator.com/translate"
params = "?api-version=3.0&from=pt&to=en&to=es"
headers = {
    "Ocp-Apim-Subscription-Key": key,
    "Ocp-Apim-Subscription-Region": "brazilsouth",
    "Content-Type": "application/json"
}
body = [{"Text": "Olá, mundo!"}]

response = requests.post(path + params, headers=headers, json=body)
translations = response.json()[0]["translations"]
for t in translations:
    print(f"{t['to']}: {t['text']}")
```

### 7.5 Speech

| Serviço | Descrição |
|---|---|
| **Speech-to-Text** | Transcrição de áudio em tempo real ou batch |
| **Text-to-Speech** | Síntese de fala com vozes naturais (neural TTS) |
| **Speech Translation** | Tradução simultânea de fala |
| **Speaker Recognition** | Identificação de quem está falando |
| **Custom Speech** | Modelo personalizado para vocabulário específico |
| **Custom Voice** | Voz sintética personalizada (requer aprovação) |

```python
import azure.cognitiveservices.speech as speechsdk

speech_config = speechsdk.SpeechConfig(
    subscription=key, region="brazilsouth"
)

# Speech-to-Text
recognizer = speechsdk.SpeechRecognizer(
    speech_config=speech_config,
    language="pt-BR"
)
result = recognizer.recognize_once()
print(f"Transcrito: {result.text}")

# Text-to-Speech
synthesizer = speechsdk.SpeechSynthesizer(speech_config=speech_config)
result = synthesizer.speak_text_async("Olá, bem-vindo ao Azure AI").get()
```

---

## 8. Custom Text Classification e Custom NER

### 8.1 Custom Text Classification

- Classifica documentos em categorias predefinidas
- **Single-label:** Uma categoria por documento
- **Multi-label:** Várias categorias por documento
- Processo: rotular dados → treinar → avaliar → implantar

### 8.2 Custom Named Entity Recognition (CNER)

- Extrai entidades específicas do domínio (ex: números de processo, códigos de produto)
- Rotular entidades no Language Studio → treinar → publicar
- Exemplo: Extrair `NomeDoMedicamento`, `Dosagem`, `Paciente` de receitas médicas

---

## 9. Implementação de Soluções com Azure AI Search

### 9.1 Conceitos Fundamentais

| Componente | Descrição |
|---|---|
| **Search Service** | Recurso Azure (free, basic, standard) |
| **Index** | Coleção de documentos pesquisáveis |
| **Indexer** | Pipeline de ingestão automatizada |
| **Skillset** | Conjunto de habilidades de IA para enriquecimento |
| **Data Source** | Origem dos dados (Blob Storage, SQL, Cosmos DB) |
| **Knowledge Store** | Saída do enriquecimento para análise posterior |

```python
from azure.search.documents import SearchClient
from azure.search.documents.indexes import SearchIndexClient
from azure.core.credentials import AzureKeyCredential

# Criar um índice
index_client = SearchIndexClient(endpoint, AzureKeyCredential(key))
index_client.create_index(novo_index)

# Indexar documentos
search_client = SearchClient(endpoint, "meu-index", AzureKeyCredential(key))
documents = [
    {"id": "1", "title": "Azure AI", "content": "Serviços de IA no Azure"},
    {"id": "2", "title": "Machine Learning", "content": "ML com Python"}
]
search_client.upload_documents(documents)

# Buscar
results = search_client.search(query="IA no Azure")
for result in results:
    print(f"{result['title']}: {result['content']}")
    print(f"Score: {result['@search.score']}")
```

### 9.2 Tipos de Search

| Tipo | Descrição |
|---|---|
| **Full-text search** | Busca lexical com Lucene, suporte a fuzzy, regex |
| **Vector search** | Busca semântica por similaridade de embeddings |
| **Hybrid search** | Combina resultados textuais + vetoriais |
| **Semantic reranking** | Reordena resultados com modelos de linguagem |
| **Multimodal search** | Busca em imagens, texto, vídeo combinados |
| **Agentic retrieval** | Busca adaptativa com agentes (RAG avançado) |

### 9.3 AI Enrichment (Skillsets)

**Habilidades cognitivas pré-construídas:**
- OCR, NER, PII Detection, Sentiment, Key Phrases, Translation
- Language Detection, Entity Recognition, Custom Entity Lookup
- Image Analysis (tags, legendas)

```json
{
  "skillset": {
    "skills": [
      {
        "@odata.type": "#Microsoft.Skills.Text.EntityRecognitionSkill",
        "categories": ["Person", "Location", "Organization"],
        "inputs": [{"name": "text", "source": "/document/content"}],
        "outputs": [{"name": "entities", "targetName": "entities"}]
      }
    ]
  }
}
```

### 9.4 Knowledge Store

- Projeção do conteúdo enriquecido em Azure Storage (tables, blobs, files)
- Permite análises adicionais com Power BI, Synapse, etc.
- Projeções: **table projections** (analítico), **object projections** (JSON), **file projections**

---

## 10. Azure Document Intelligence

### 10.1 Modelos Pré-Construídos

| Modelo | Para que serve |
|---|---|
| **Read** | Extração de texto impresso/manuscrito |
| **Layout** | Estrutura de documento (tabelas, marcas, seleção) |
| **Invoice** | Faturas (total, data, fornecedor, itens) |
| **Receipt** | Comprovantes (merchant, total, impostos) |
| **Identity Document** | RG, CNH, passaporte |
| **Health Insurance Card** | Cartão do SUS / plano de saúde |
| **Contract** | Cláusulas, partes, datas |
| **US Tax** | Formulários fiscais dos EUA (W-2, 1098, 1040) |
| **Marriage Certificate** | Certidão de casamento |
| **Custom extraction** | Extração de campos personalizados |

### 10.2 Custom Models

| Tipo | Descrição |
|---|---|
| **Custom Extraction** | Extrai campos específicos (nome, CPF, valor) |
| **Custom Classification** | Classifica documentos por tipo (fatura vs contrato) |
| **Composed Model** | Combina vários modelos personalizados |

```python
from azure.ai.documentintelligence import DocumentIntelligenceClient
from azure.ai.documentintelligence.models import AnalyzeDocumentRequest

client = DocumentIntelligenceClient(endpoint, AzureKeyCredential(key))

with open("fatura.pdf", "rb") as f:
    poller = client.begin_analyze_document(
        "prebuilt-invoice", analyze_request=f, content_type="application/pdf"
    )
result = poller.result()

for doc in result.documents:
    print(f"Fornecedor: {doc.fields.get('VendorName').value}")
    print(f"Total: {doc.fields.get('InvoiceTotal').value}")
    print(f"Data: {doc.fields.get('InvoiceDate').value}")
```

### 10.3 Document Intelligence Studio

- Ambiente visual em https://documentintelligence.ai.azure.com
- Testar modelos pré-construídos
- Rotular dados e treinar modelos customizados
- Exportar em JSON, Tabelas, etc.

---

## 11. Azure Content Understanding

### 11.1 Visão Geral

**Content Understanding** analisa múltiplas modalidades em uma única API:

| Modalidade | Exemplos |
|---|---|
| **Document** | PDFs, Word, PowerPoint, Excel |
| **Image** | JPEG, PNG, BMP |
| **Audio** | MP3, WAV, transcrição de fala |
| **Video** | MP4, extração de quadros, transcrição |
| **Face** | Detecção e identificação de pessoas |

### 11.2 Analyzers

- **Standard mode:** Rápido, custo baixo, precisão moderada
- **Pro mode:** Mais profundo, maior custo, maior precisão
- **Prebuilt analyzers:** Prontos para tipos comuns de conteúdo
- **Custom analyzers:** Treinados com seus dados para extração específica

### 11.3 Classificação e Roteamento

- Classifica conteúdo por tipo antes de aplicar o analyzer correto
- Útil em pipelines de automação (RPA) — ex.:一封 chegou — classificar → rotear para analyzer de nota fiscal

---

## 12. Laboratórios Práticos e Dicas de Prova

### 12.1 Laboratórios Recomendados (Microsoft Learn)

| Módulo | Tópico |
|---|---|
| [Create and consume Azure AI services](https://learn.microsoft.com/en-us/training/modules/create-manage-cognitive-services/) | Provisionamento e consumo |
| [Analyze images with Computer Vision](https://learn.microsoft.com/en-us/training/modules/analyze-images-computer-vision/) | Visão computacional |
| [Extract text from images with OCR](https://learn.microsoft.com/en-us/training/modules/extract-text-from-images/) | OCR |
| [Analyze text with Language service](https://learn.microsoft.com/en-us/training/modules/analyze-text-with-language-service/) | NLP |
| [Create conversational language understanding](https://learn.microsoft.com/en-us/training/modules/create-language-understanding-client-application/) | CLU |
| [Create a knowledge base with Azure AI Search](https://learn.microsoft.com/en-us/training/modules/create-azure-cognitive-search-solution/) | Search |
| [Extract data with Document Intelligence](https://learn.microsoft.com/en-us/training/modules/use-prebuilt-form-recognizer-models/) | Document Intelligence |
| [Implement RAG with Azure AI Search](https://learn.microsoft.com/en-us/training/modules/implement-rag-with-ai-search/) | RAG |
| [Build an agent with Foundry](https://learn.microsoft.com/en-us/training/modules/build-ai-agent-with-azure-ai-foundry/) | Agentes |
| [Implement responsible AI](https://learn.microsoft.com/en-us/training/modules/responsible-ai-principles/) | IA Responsável |

### 12.2 Dicas para a Prova

1. **Entenda as diferenças entre os serviços:** Não confunda Custom Vision (classificação de imagem) com Vision (análise geral) ou Document Intelligence (extração de dados de docs)
2. **Saiba quando usar cada Search:** Full-text para busca textual exata, Vector para similaridade semântica, Hybrid para melhor resultado
3. **Conheça a hierarquia do Foundry:** Foundry Resource → Project → Agent/Model/Deployment
4. **Decore os endpoints e headers de autenticação:** `Ocp-Apim-Subscription-Key` é padrão nos AI Services
5. **Responsible AI:** Saiba os 6 princípios e como Content Safety implementa cada um
6. **RAG flow:** Chunking → Embedding → Indexing → Retrieval → Generation
7. **Agentes vs Functions:** Function calling é uma ferramenta do modelo; agente é um sistema autônomo que pode usar function calling, RAG, memória, etc.
8. **MCP é o protocolo futuro** para conectar agentes a ferramentas externas de forma padronizada

### 12.3 Referências de Estudo

| Recurso | Link |
|---|---|
| **Página oficial AI-102** | https://learn.microsoft.com/en-us/credentials/certifications/exams/ai-102/ |
| **Foundry Tools (ex-AI Services)** | https://learn.microsoft.com/en-us/azure/ai-services/what-are-ai-services |
| **Microsoft Foundry** | https://learn.microsoft.com/en-us/azure/foundry/what-is-foundry |
| **Document Intelligence** | https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/ |
| **Language Service** | https://learn.microsoft.com/en-us/azure/ai-services/language-service/ |
| **Azure AI Search** | https://learn.microsoft.com/en-us/azure/search/ |
| **Content Safety** | https://learn.microsoft.com/en-us/azure/ai-services/content-safety/ |
| **Content Understanding** | https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/ |
| **Agentes no Foundry** | https://learn.microsoft.com/en-us/azure/foundry/agents/overview |
| **Vision** | https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/ |
| **Minhas anotações de prova** | https://github.com/rodolfoov/certificacoes |

---

> **Bons estudos!** Lembre-se: mesmo com a certificação aposentada, o conhecimento prático de Azure AI Services, Foundry, OpenAI, Search, Document Intelligence e agentes é altamente valorizado no mercado.

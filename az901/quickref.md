# AI-901 Quick Reference — Cola Sheet

**Microsoft Azure AI Fundamentals**  
Aprovação: 700 | Duração: 45 min | ~40-50 questões

---

## 1. Naming Evolution (cai na prova)

| Antigo | Novo |
|--------|------|
| Azure AI Studio / Azure AI Foundry | **Microsoft Foundry** |
| Azure AI Services | **Foundry Tools** |
| Assistants API (v0.5/v1) | **Responses API (Agents v2)** |
| Hub + múltiplos recursos | **Foundry resource único** (com projects) |
| Threads, Messages, Runs | **Conversations, Items, Responses** |
| SDKs espalhados | **`azure-ai-projects`** (unificado) |

---

## 2. Arquitetura Foundry

```
Foundry Resource (governance)
├── Model Deployments
├── Security / Networking
├── Connections (Storage, Key Vault, AI Search)
└── Project (dev boundary)
    ├── Project Assets
    └── Project-scoped RBAC
```

**Provider:** `Microsoft.CognitiveServices` (Foundry, OpenAI, Speech, Language, Vision, CU)

---

## 3. Deployment Types

| Tipo | Escopo | Cobrança | Uso |
|------|--------|----------|-----|
| **Global Standard** | Cross-region | Pay-per-token | Baixa latência, qualquer região |
| **Global Provisioned** | Cross-region | Reservado/hora | Carga previsível |
| **Global Batch** | Cross-region | Batch (~50%) | Grandes volumes assíncronos |
| **Data Zone Std/Prov/Batch** | Zona US/EU | Token/reservado/batch | Compliance |
| **Regional Standard** | Região única | Pay-per-token | Dados não saem da região |
| **Regional Provisioned** | Região única | Reservado/hora | Latência + residência |
| **Developer** | Qualquer | Token | Fine-tuning; sem SLA; 24h |

---

## 4. Foundry Tools (antigos Azure AI Services)

| Serviço | O que faz |
|---------|-----------|
| **Speech** | STT, TTS, tradução, speaker recognition |
| **Language** | Sentimento, entidades, PII, sumarização, idioma |
| **Vision** | OCR, detecção de objetos, legendagem |
| **Content Understanding** | Extração multi-modal: docs, imagens, áudio, vídeo |
| **Content Safety** | Detecção de conteúdo indesejado |
| **Translator** | Tradução 100+ idiomas |
| **Azure AI Search** | Busca cloud com IA + vector store |

---

## 5. Parâmetros de Modelo

| Parâmetro | Efeito |
|-----------|--------|
| **Temperature** (0–2) | Baixo = determinístico | Alto = criativo |
| **Top P** (0–1) | Nucleus sampling — alternativa à temperature |
| **Max Tokens** | Limite da resposta (input + output) |
| **Stop Sequences** | Strings que param a geração |
| **Frequency Penalty** | Reduz repetição de palavras |
| **Presence Penalty** | Incentiva novos tópicos |

---

## 6. Agentes

```
Agente = Modelo + System Instructions + Tools/MCP + Knowledge + Memory + Guardrails
```

- **System Instructions:** Prompt que define comportamento
- **Tools:** Tool catalog + MCP (Model Context Protocol)
- **Knowledge:** Azure AI Search + fontes corporativas
- **Guardrails:** Filtros em input, output, tool calls, tool responses
- **Playground:** Testar antes de codificar
- **SDK:** `azure-ai-projects` (Python)

---

## 7. IA Responsável — 6 Princípios (FRPITA)

| Princípio | O que significa |
|-----------|----------------|
| **F**airness | Justiça — não discriminar grupos |
| **R**eliability & Safety | Confiável e seguro |
| **P**rivacy & Security | Privacidade e segurança dos dados |
| **I**nclusiveness | Inclusivo para todos |
| **T**ransparency | Transparente — explicável |
| **A**ccountability | Responsabilidade — quem responde? |

---

## 8. RBAC — Papéis no Foundry

| Papel | Permissão |
|-------|-----------|
| **Foundry User** | Acesso a projetos, criar agentes |
| **Foundry Owner** | Controle total do recurso |
| **Foundry Account Owner** | Gerenciar conta |
| **Foundry Project Manager** | Gerenciar projetos |

Separação **control plane** (criar recursos) vs **data plane** (criar agentes).

---

## 9. Knowledge & Grounding (RAG)

```
Dados (SharePoint, Fabric, Blob) → Azure AI Search → Agent → Resposta
                       ↕
              MCP + Tool Catalog
```

- **Permission-aware:** Respeita permissões existentes
- **Automático:** Indexação, vetorização, chunking
- **Fontes:** SharePoint, Fabric, OneLake, Blob Storage, Azure AI Search

---

## 10. Fluxo de Desenvolvimento

```
1. Criar Foundry Resource (portal Azure)
2. Criar Projeto + Deploy Modelo (ai.azure.com)
3. Testar no Playground
4. Construir Agente (instructions + tools + knowledge)
5. Avaliar + Deploy + Monitor
```

---

## 11. Laboratórios (labs/)

| Lab | Arquivo |
|-----|---------|
| Chat Client SDK | `labs/chat-client.py` |
| Agent Client SDK | `labs/agent-client.py` |
| Text Analysis | `labs/text-analysis.py` |
| Speech STT/TTS | `labs/speech-stt.py` |
| Content Understanding | `labs/content-understanding.py` |
| Multimodal Prompt | `labs/multimodal-prompt.py` |

---

## 12. Recursos Essenciais

| Recurso | Link |
|---------|------|
| Foundry Portal | https://ai.azure.com |
| Learning Path | [aka.ms/AI901-LearningPath](https://learn.microsoft.com/en-us/training/paths/get-started-ai-apps-agents/) |
| Study Guide | [aka.ms/AI901-StudyGuide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-901) |
| Practice Assessment | [AI Skills Navigator](https://aiskillsnavigator.microsoft.com/credentials/cert-83587e0a0754cfee561ade3e27d9fa1cdaf15ae03be52d2413b2b858d1b4eda4) |
| Simulado | `index.html` (40 questões) |
| Apresentação | `estudo.html` (22 slides) |

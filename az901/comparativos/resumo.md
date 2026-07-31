# Foundry vs LangChain vs Bedrock vs Claude vs OpenAI — Resumo Comparativo

**Tabela resumo para consulta rápida**  
Julho 2026

---

## Matriz de Capacidades

| Capacidade | Foundry | LangChain | Bedrock | Claude (Anthropic) | OpenAI |
|------------|---------|-----------|---------|-------------------|--------|
| **Tipo** | Plataforma cloud | Framework open-source | Plataforma cloud | Modelo + API | Modelo + API + App |
| **Provedor** | Microsoft Azure | Community / LangChain Inc. | Amazon AWS | Anthropic | OpenAI |
| **Modelos próprios** | Phi, Florence | ❌ | Titan | Claude | GPT, DALL-E, Whisper |
| **Catálogo de modelos** | 1.900+ | Via provedor | Claude, Llama, Titan | Só Claude | Só OpenAI |
| **Agentes** | ✅ Nativo | ✅ AgentExecutor | ✅ Agents Bedrock | ⚠️ Tool use API | ✅ Assistants/Responses |
| **MCP** | ✅ Nativo | ⚠️ Manual | ❌ (Lambda) | ✅ (2026) | ⚠️ Function calling |
| **RAG** | ✅ Knowledge + AI Search | ✅ RetrievalQA | ✅ Knowledge Bases | ❌ Manual | ✅ Vector Store |
| **Workflows visuais** | ✅ Portal | ❌ Código | ⚠️ Step Functions | ❌ | ❌ |
| **Speech** | ✅ Azure Speech | ❌ | ⚠️ Transcribe+Polly | ❌ | ✅ Whisper + TTS |
| **Visão** | ✅ Azure Vision | ❌ | ⚠️ Rekognition | ⚠️ Via prompt | ✅ GPT-4o vision |
| **NLP** | ✅ Azure Language | ⚠️ Integração | ⚠️ Comprehend | ⚠️ Via prompt | ⚠️ Via prompt |
| **Content Understanding** | ✅ Nativo | ❌ | ❌ | ❌ | ❌ |
| **ChatGPT / App consumidor** | ❌ | ❌ | ❌ | ✅ Claude.ai | ✅ ChatGPT |
| **Guardrails** | ✅ Content filters | ❌ | ✅ Guardrails | ✅ Constitutional AI | ✅ Moderation |
| **RBAC** | ✅ Azure RBAC | ❌ | ✅ AWS IAM | ❌ | ⚠️ Projects |
| **Network isolation** | ✅ Private Link, VNet | ❌ | ✅ VPC | ❌ | ❌ |
| **Observabilidade** | ✅ Built-in + Monitor | ⚠️ LangSmith (pago) | ✅ CloudWatch | ❌ | ⚠️ Dashboard |
| **Avaliações** | ✅ Built-in | ⚠️ LangSmith | ✅ Model eval | ❌ | ❌ |
| **Fine-tuning** | ✅ Integrado | ⚠️ Via provedor | ✅ Bedrock | ✅ API | ✅ API |
| **Precificação** | Pay-per-use | Gratuito | Pay-per-use | Pay-per-token | Pay-per-token |
| **Código aberto** | ❌ | ✅ MIT | ❌ | ❌ | ❌ |
| **SDK** | `azure-ai-projects` | `langchain` | `boto3` | `anthropic` | `openai` |
| **Portal** | ai.azure.com | ❌ | AWS Console | console.anthropic.com | platform.openai.com |
| **App consumidor** | ❌ | ❌ | ❌ | Claude.ai | ChatGPT |
| **Cai no AI-901?** | ✅ **55-60%** | ❌ | ❌ | ❌ | ❌ |
| **App consumidor** | ❌ | ❌ | ❌ | Claude.ai | ChatGPT |

---

## Árvore de decisão

```
Você precisa de...
│
├── Uma plataforma completa para construir e governar agentes de IA?
│     ├── Está no ecossistema Microsoft/Azure?
│     │     └── Microsoft Foundry ✅
│     │
│     ├── Está no ecossistema AWS?
│     │     └── Amazon Bedrock ✅
│     │
│     └── Máxima flexibilidade (qualquer cloud + local)?
│           └── LangChain ✅
│
├── Só um modelo excelente via API?
│     ├── Qualidade de texto + segurança → Claude (Anthropic)
│     ├── Performance geral + ferramentas → OpenAI (GPT-4o)
│     └── Ambos disponíveis no Foundry via catálogo
│
├── Um aplicativo consumidor pronto?
│     ├── Assistente pessoal → ChatGPT (OpenAI)
│     └── Assistente com IA constitucional → Claude.ai (Anthropic)
│
└── Serviços gerenciados de IA (Speech, Visão, NLP)?
      ├── Azure → Foundry Tools ✅ (tudo integrado)
      └── AWS → Bedrock + serviços AWS separados
```

---

## Links rápidos

| Documento | Arquivo |
|-----------|---------|
| Foundry vs LangChain (detalhado) | `foundry-vs-langchain.md` |
| Foundry vs Bedrock (detalhado) | `foundry-vs-bedrock.md` |
| Foundry vs Claude (detalhado) | `foundry-vs-claude.md` |
| Foundry vs OpenAI (detalhado) | `foundry-vs-openai.md` |
| Foundry vs OpenClaw (detalhado) | `foundry-vs-openclaw.md` |
| Foundry vs OpenRouter (detalhado) | `foundry-vs-openrouter.md` |
| Foundry vs Nous Hermes (detalhado) | `foundry-vs-hermes.md` |
| Foundry vs CrewAI (detalhado) | `foundry-vs-crewai.md` |
| Foundry vs Copilot Studio (detalhado) | `foundry-vs-copilotstudio.md` |

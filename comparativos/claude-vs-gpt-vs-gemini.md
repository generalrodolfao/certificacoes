# Claude vs GPT vs Gemini — Modelos Frontier (2026)

**Comparativo de modelos de fronteira para arquitetura de IA, agentes e análise de documentos**  
Julho 2026 · Atualizado com dados de pricing públicos (Anthropic, OpenAI, Google)

> ⚠️ **Nota importante:** modelos de IA mudam rápido. Preços, context windows e nomes de
> modelos aqui são **indicativos** e refletem o que estava vigente em jul/2026 nas páginas
> oficiais de pricing (platform.claude.com, developers.openai.com, ai.google.dev). Antes de
> decidir ou orçar, **verifique a documentação oficial do provedor** — versões novas chegam a
> cada poucos meses e os valores são reajustados.

---

## 1. Visão Geral

| Dimensão | Claude (Anthropic) | GPT (OpenAI) | Gemini (Google) |
|----------|-------------------|--------------|-----------------|
| **Família de modelos** | Opus (premium) · Sonnet (equilíbrio) · Haiku (rápido) | GPT-5.x (geral/código) · o-series (raciocínio) | Pro (raciocínio) · Flash (equilíbrio) · Flash-Lite (barato) |
| **Foco declarado** | Agentes, código, escrita longa, segurança | Coding/agentes + ecossistema (ChatGPT, Codex) | Contexto longo, multimodal, integração Google |
| **Diferencial de arquitetura** | Prompt caching robusto, thinking estendido, Constitutional AI | Reasoning effort configurável (none→high) | Hybrid reasoning, native thinking, 1M de contexto em todas as tiers |
| **Onde acessar** | API Anthropic, Bedrock, Vertex, Azure Foundry | API OpenAI, Azure Foundry | AI Studio, Vertex AI |
| **Assinatura consumidor** | Claude (Max/Pro) | ChatGPT Plus/Pro | Google AI Pro |
| **Diferencial de mercado** | Melhor da classe em código/agentes e escrita | Maior ecossistema de produtos e ferramentas | Melhor custo-benefício em contexto longo |

---

## 2. Capacidades

### 2.1 Texto e raciocínio

| Capacidade | Claude | GPT | Gemini |
|------------|--------|-----|--------|
| **Escrita/longa forma** | ★★★★★ (referência em prosa, documentação) | ★★★★☆ | ★★★★☆ |
| **Raciocínio matemático/lógico** | ★★★★★ (thinking estendido) | ★★★★★ (o-series, effort configurável) | ★★★★★ (thinking nativo) |
| **Instruções complexas** | ★★★★★ | ★★★★★ | ★★★★☆ |
| **Raciocínio "silencioso" (extended thinking)** | ✅ Opus/Sonnet | ✅ GPT-5.x (effort) + o-series | ✅ Pro/Flash (thinking budgets) |
| **Modelos "não-pensantes" para latência** | ✅ Haiku | ✅ GPT-5.x com effort=none | ✅ Flash-Lite |

### 2.2 Código

| Capacidade | Claude | GPT | Gemini |
|------------|--------|-----|--------|
| **Geração de código** | ★★★★★ (referência em SWE-bench, agentic coding) | ★★★★★ (GPT-5.x é posicionado para coding/agentes) | ★★★★☆ (Fortíssimo em 2026, evoluiu muito) |
| **Agente de código no terminal** | ✅ Claude Code (CLI nativo) | ✅ Codex CLI | ⚠️ AI Studio/JetBrains, sem CLI first-class |
| **Refatoração de repositórios grandes** | ★★★★★ (bom em contexto de código) | ★★★★☆ | ★★★★☆ (1M de contexto ajuda) |
| **Multi-arquivo / agentic edits** | ★★★★★ (padrão do mercado em 2026) | ★★★★☆ | ★★★★☆ |
| **Geração de teste/legado** | ★★★★★ | ★★★★☆ | ★★★★☆ |

### 2.3 Contexto longo

| Modelo | Context window | Max output | Nota |
|--------|---------------|-----------|------|
| Claude Opus 4.5 | 200K (padrão) / 1M (long context, modelos 4.6+) | 64K | Pricing uniforme no contexto todo (a partir de 4.6) |
| Claude Sonnet 4.5 | 200K | 64K | Sonnet 4.6: 1M de contexto ao mesmo preço |
| Claude Haiku 4.5 | 200K | 64K | Barato para sumarização longa |
| GPT-5.1 | **400K** | 128K | Flagship atual para coding/agentes |
| GPT-5.x (outros) | 272K–1,5M (segundo a versão) | 128K | Contexto grande em várias tiers |
| o3 / o4-mini | 200K | 100K | Raciocínio puro, mais lento |
| Gemini 2.5 Pro | **1M** (até 2M em versões 3.x) | 66K | 1M de contexto **em todas as tiers** — o grande diferencial |
| Gemini 2.5 Flash | **1M** | 65K | Contexto longo a preço de modelo barato |

> **Leitura prática:** Gemini ganha em contexto longo "para todo mundo" (1M até na Flash-Lite).
> Claude oferece 1M nos modelos top (Sonnet 4.6+), GPT-5.1 dá 400K com o maior max output
> (128K). Para "cabe aquele PDF de 500 páginas inteiro", Gemini é o mais simples de orçar.

### 2.4 Multimodal

| Capacidade | Claude | GPT | Gemini |
|------------|--------|-----|--------|
| **Imagem (input)** | ✅ | ✅ | ✅ |
| **Áudio (input)** | ✅ (Sonnet/Opus) | ✅ | ✅ (nativo, incluindo vídeo) |
| **Vídeo (input)** | ⚠️ Parcial | ⚠️ Limitado | ✅ **Nativo (o melhor do trio)** |
| **Geração de imagem** | ❌ (via parcerias/tools) | ✅ DALL-E / gpt-image | ✅ Imagen |
| **OCR/documentos** | ✅ Forte | ✅ Forte | ✅ Forte |
| **Tabelas/gráficos complexos** | ★★★★★ | ★★★★☆ | ★★★★☆ |

> **Leitura prática:** para **análise de documentos** (PDFs, OCR, tabelas), os três servem bem.
> Para **vídeo**, Gemini é o mais nativo. Para **gerar** imagem, GPT/Gemini têm modelos próprios;
> Claude depende de tools externas.

---

## 3. Preços por token (indicativos, jul/2026)

Preços em **US$ por 1 milhão de tokens** (input/output), via API direta. Com prompt caching
(input em cache) o custo de input cai ~10x nos três provedores. Batch ~50% off.

| Modelo | Input (US$/MTok) | Output (US$/MTok) | Contexto | Nota de preço |
|--------|------------------|-------------------|----------|---------------|
| Claude Opus 4.5 | $5.00 | $25.00 | 200K | O mais caro da linha Claude |
| Claude Sonnet 4.5 | $3.00 | $15.00 | 200K | Melhor equilíbrio |
| Claude Haiku 4.5 | $1.00 | $5.00 | 200K | Barato para tarefas simples |
| GPT-5.1 | $1.25 | $10.00 | 400K | Flagship coding/agentes |
| GPT-5.4 | $2.50 | $15.00 | ~1,1M | Versão mais capaz da família |
| o3 | $2.00 | $8.00 | 200K | Raciocínio: tokens de pensamento cobrados como output (3–10x o custo efetivo) |
| o4-mini | $1.10 | $4.40 | 200K | Raciocínio barato |
| Gemini 2.5 Pro | $1.25 | $10.00 | 1M | >200K tokens: $2.50/$15.00 |
| Gemini 2.5 Flash | $0.30 | $2.50 | 1M | O melhor custo-benefício |
| Gemini 2.5 Flash-Lite | $0.10 | $0.40 | 1M | O mais barato dos três ecossistemas |

**Comparativo de custo de um cenário real (100K input + 25K output por dia):**

| Modelo | Custo diário (US$) | Custo mensal (US$) |
|--------|-------------------|--------------------|
| Claude Opus 4.5 | $0.50 + $0.625 = $1.13 | ~$34 |
| Claude Sonnet 4.5 | $0.30 + $0.375 = $0.68 | ~$20 |
| GPT-5.1 | $0.125 + $0.25 = $0.38 | ~$11 |
| Gemini 2.5 Pro | $0.125 + $0.25 = $0.38 | ~$11 |
| Gemini 2.5 Flash | $0.03 + $0.0625 = $0.09 | ~$2,8 |

> **Leitura de custo:** a ordem do mais barato para o mais caro em tarefa equivalente é
> tipicamente **Gemini Flash < GPT-5.1 < Gemini Pro/Sonnet < Opus**. Mas cuidado: preço por
> token não é custo total — um modelo que "erra" e exige re-tentativas ou um modelo de
> raciocínio que emite 5x tokens escondidos pode sair mais caro no fim. Modelos de raciocínio
> (o-series, thinking) cobram os **tokens de pensamento como output**.

---

## 4. Pontos fortes por caso de uso

| Caso de uso | Claude | GPT | Gemini |
|-------------|--------|-----|--------|
| **Coding (assistente/agente)** | 🥇 Claude Code + Agent SDK; melhor em refactor e agentic edits | 🥈 GPT-5.1 posicionado para coding; Codex + GitHub Copilot | 🥉 Melhorou muito; forte com contexto 1M de repositório |
| **Agentes (tool use, MCP)** | 🥇 Inventou o MCP; SDK maduro (Python/TS), subagents, permissões | 🥈 Agents SDK + Responses API; ecossistema enorme de ferramentas | 🥉 ADK/Vertex Agent Builder; forte em grounding com Google Search |
| **RAG / conhecimento corporativo** | ✅ Forte em geração grounded e sumarização; RAG é "trazer contexto" | ✅ File Search, vector stores | ✅ 1M de contexto + grounding nativo com Search/Google Maps |
| **Análise de documentos** | ✅ Excelente em extração e síntese | ✅ Excelente | ✅ Excelente; 1M contexto ajuda com lotes inteiros |
| **Empresa / enterprise** | ✅ API direta, Bedrock/Vertex/Azure para residência de dados | ✅ Azure Foundry, robusto | ✅ Vertex AI com governança Google Cloud |
| **Latência alta em volume** | ✅ Haiku | ✅ GPT-5.x effort=none / nano | ✅ Flash-Lite (mais barato em escala) |
| **Multimodal (vídeo/áudio)** | ⚠️ Texto/imagem principalmente | ⚠️ Parcial | 🥇 Nativo (vídeo + áudio) |

---

## 5. MCP e Ecossistema

| Aspecto | Claude | GPT | Gemini |
|---------|--------|-----|--------|
| **MCP (Model Context Protocol)** | ✅ **Criador do MCP**; nativo no Agent SDK e Claude Code (servers in-process) | ✅ Suporte via Agents SDK (client) | ✅ Suporte via ADK / Vertex (client) |
| **Registro de ferramentas** | Ecossistema MCP (10.000+ servers ativos, 2026) | Function calling + tools do ChatGPT | Function calling + extensões |
| **SDKs oficiais** | `anthropic` (Python/JS/Go/Java) + Agent SDK (Python/TS) | `openai` (Python/JS) + Agents SDK | `google-genai` + Vertex SDKs |
| **CLI de agente de código** | Claude Code (referência) | Codex CLI | ⚠️ Sem equivalente direto |
| **Interface consumidora** | claude.ai (apps/chat) | ChatGPT + GPT Store | Gemini app + AI Studio |
| **Fine-tuning** | ✅ (API, modelos selecionados) | ✅ (API + platform) | ✅ (Vertex tuning) |
| **Prompt caching** | ✅ (5M/1h windows, até ~10x mais barato) | ✅ (cache automático) | ✅ (context caching) |

> **Leitura de ecossistema:** o MCP virou o padrão aberto da indústria (agora sob a Linux
> Foundation/AAIF) — os **três provedores são clientes MCP**. A diferença está no entorno:
> Claude tem o ferramental mais maduro para agentes de código; OpenAI tem o maior ecossistema
> de produtos (ChatGPT, GPTs, Copilot/GitHub); Gemini está embutido no ecossistema Google
> (Vertex, BigQuery, Workspace, Android).

---

## 6. Quando usar qual — casos práticos

### Arquitetura de IA (produto com LLM)

| Situação | Recomendação | Por quê |
|----------|--------------|---------|
| Produto de **código/desenvolvimento** (assistente de dev, automação de repositório) | **Claude Sonnet** | Melhor agente de código; Claude Code pronto |
| Produto com **contexto enorme** (processar livro inteiro, codebase inteiro, 1000 páginas de contrato) | **Gemini Pro/Flash** | 1M de contexto em todas as tiers; custo baixo |
| Produto com **vídeo/áudio** no input | **Gemini** | Multimodal nativo, melhor do mercado |
| Produto **consumer/chat de massa** com orçamento apertado | **Gemini Flash-Lite** ou **GPT-5.x effort=none** | Menor custo/token e latência controlada |
| **Raciocínio pesado** (math, lógica, código difícil) | **GPT-5.x high effort** ou **Claude Opus/Sonnet thinking** | Melhores em raciocínio; o-series também (mais lento) |
| **Escrita de qualidade** (documentação, marketing, relatórios) | **Claude Opus/Sonnet** | Referência em prosa |

### Agentes (construção)

| Situação | Recomendação | Por quê |
|----------|--------------|---------|
| Agente de **código no terminal/IDE** | **Claude** (Agent SDK + Claude Code) | Harness pronto: subagents, permissões, MCP, sandbox |
| Agente **multi-ferramenta** conectado a APIs externas | **Qualquer um — use MCP** | MCP é padrão aberto; build uma vez, roda em qualquer cliente |
| Agente **com busca/grounding** em dados Google (Search, Maps, Drive) | **Gemini** | Grounding nativo, menor latência de integração |
| Agente dentro do **ecossistema OpenAI** (ChatGPT/GPTs/Copilot) | **GPT** | Ferramentas prontas, marketplace de GPTs |
| Agente **enterprise governado** (RBAC, residência de dados, compliance) | **Qualquer um via cloud** (Bedrock/Vertex/Azure Foundry) | A camada de plataforma importa mais que o modelo |

### Análise de documentos / RAG

| Situação | Recomendação | Por quê |
|----------|--------------|---------|
| **RAG** com base de conhecimento proprietária | **Claude Sonnet** ou **GPT-5.1** | Melhor fidelidade de resposta grounded; cache barato para prefixos |
| Documento **inteiro no contexto** (sem RAG, sem chunking) | **Gemini Pro** (1M) | Evita montar pipeline de RAG para 1–2 docs gigantes |
| Lote grande de **documentos médios** (faturas, contratos) | **Gemini Flash** ou **Claude Haiku** | Custo por documento baixo; qualidade boa o suficiente |
| Extração de dados de **PDFs com tabelas/imagens** | **Claude Sonnet** | Forte em OCR/estrutura; mais fácil de evoluir para agente |

---

## 7. Resumo executivo

1. **Código e agentes:** Claude lidera (Claude Code + Agent SDK + MCP). GPT-5.1 é concorrente
   forte com o ecossistema OpenAI/Copilot.
2. **Contexto longo e custo:** Gemini lidera — 1M de tokens em todas as tiers, com Flash-Lite
   no menor preço/token do mercado.
3. **Raciocínio:** os três têm; GPT-5.x (effort configurável) e Claude (thinking estendido) são
   os mais fáceis de sintonizar; o-series é o mais "puro" e lento.
4. **Enterprise:** a decisão real costuma ser a **plataforma** (onde o modelo roda), não o
   modelo — todos os três estão disponíveis via Bedrock, Vertex e Azure Foundry.
5. **Não é binário:** a arquitetura moderna usa **vários modelos** — um frontier para raciocínio,
   um rápido/barato para volume, e MCP para conectar tudo. O que muda é *quem* é o default.
6. **Verifique sempre** os docs oficiais (platform.claude.com, developers.openai.com/api/docs/pricing,
   ai.google.dev/gemini-api/docs/pricing) — modelos e preços mudam em ciclos de meses.

---

*Fontes: pricing oficial Anthropic (platform.claude.com/docs/en/about-claude/pricing), OpenAI
(developers.openai.com/api/docs/pricing e docs/models/gpt-5.1), Google Gemini (ai.google.dev/gemini-api/docs/pricing),
agregadores de preço (pricepertoken.com, tokenrate.dev, devtk.ai) e docs do Claude Agent SDK
(code.claude.com/docs/en/agent-sdk). Dados verificados em jul/2026 — sujeito a mudança.*

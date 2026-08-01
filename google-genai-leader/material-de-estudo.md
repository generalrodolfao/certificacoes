# Guia de Estudo — Google Cloud Generative AI Leader

> **Certificação:** Google Cloud Certified: Generative AI Leader (GenAI Leader)
> **Nível:** Foundational (não exige experiência técnica nem código)
> **Duração da prova:** 90 minutos
> **Número de questões:** 50–60 de múltipla escolha (1 ou mais respostas corretas)
> **Nota de corte:** Não divulgada oficialmente pela Google (convenção da comunidade: ~70%)
> **Custo:** US$ 99 (mais impostos locais)
> **Validade:** 3 anos (renovação via *renewal exam* dentro da janela de elegibilidade)
> **Idiomas:** Inglês, Japonês, Espanhol (Latam), **Português (Brasil)**
> **Pré-requisito:** Nenhum. Recomendado conhecimento básico de IA/negócio
> **Esforço estimado:** 10–20 horas (é a certificação de IA mais rápida do mercado)
> **Entrega:** Online proctorada (Pearson OnVUE) ou presencial em centro de testes
> **Formato:** Prova de **estratégia/negócio** — sem código, sem infraestrutura, sem treinar modelo

---

## Índice

1. [Visão Geral e Domínios da Prova](#1-visão-geral-e-domínios-da-prova)
2. [Fundamentos de IA Generativa (~30%)](#2-fundamentos-de-ia-generativa-30)
3. [Ofertas de GenAI do Google Cloud (~35%)](#3-ofertas-de-genai-do-google-cloud-35)
4. [Técnicas para Melhorar a Saída dos Modelos (~20%)](#4-técnicas-para-melhorar-a-saída-dos-modelos-20)
5. [Estratégias de Negócio para Soluções GenAI (~15%)](#5-estratégias-de-negócio-para-soluções-genai-15)
6. [Tabelas de Conceitos](#6-tabelas-de-conceitos)
7. [IA Responsável (Responsible AI)](#7-ia-responsável-responsible-ai)
8. [Modelos Gemini e Vertex AI (2.x)](#8-modelos-gemini-e-vertex-ai-2x)
9. [Cenários Práticos de Prova](#9-cenários-práticos-de-prova)
10. [Erros Comuns](#10-erros-comuns)
11. [Estratégia de Prova e Dicas](#11-estratégia-de-prova-e-dicas)
12. [Recursos Oficiais de Estudo](#12-recursos-oficiais-de-estudo)

---

## 1. Visão Geral e Domínios da Prova

A **Generative AI Leader** é a 2ª certificação *foundational* do Google Cloud (ao lado da Cloud Digital Leader) e a **primeira certificação de IA mais rápida do mercado**: ~10–20h de estudo. Ela valida a visão de **negócio** de quem decide sobre IA generativa — gerentes, PMs, diretores, consultores — não o trabalho do engenheiro.

| Domínio | Peso |
|---------|------|
| **1. Fundamentos de IA Generativa** (Fundamentals of Generative AI) | ~30% |
| **2. Ofertas de GenAI do Google Cloud** (Google Cloud's Generative AI Offerings) | ~35% |
| **3. Técnicas para Melhorar a Saída dos Modelos** (Techniques to Improve Generative AI Model Output) | ~20% |
| **4. Estratégias de Negócio para Soluções GenAI** (Business Strategies for Successful Generative AI Solutions) | ~15% |

> ⚠️ O **Domínio 2 (35%)** é o maior e onde mais gente perde ponto — não pelos conceitos, mas pelos **nomes dos produtos**, que mudaram bastante após o Google Cloud Next '26. Decore o "job" de cada produto: **Model Garden, Agent Studio, Agent Search, Agent Platform, Customer Engagement Suite**.

**Tipos de questão:** múltipla escolha (1 resposta) e múltiplas respostas (marque 2–3), quase sempre em formato de **cenário de negócio** ("uma empresa quer X com orçamento Y… qual é a melhor abordagem?").

> 🎯 **Regra de ouro para cenários:** identifique o que o enunciado **realmente pede** — reduzir alucinação, usar dados próprios, custo, governança, velocidade de lançamento. Escolha a opção que resolve **exatamente** esse problema, no estilo "Google-like": **mais gerenciado, menor custo, mais responsável**.

---

## 2. Fundamentos de IA Generativa (~30%)

### 2.1 Hierarquia dos conceitos (memorize)

```
IA (Inteligência Artificial)
 └── Machine Learning (ML) — modelos aprendem padrões dos dados
      └── Deep Learning (DL) — redes neurais com muitas camadas
           └── IA Generativa (GenAI) — modelos que GERAM conteúdo novo
                └── Foundation Models (modelos de fundação)
                     ├── LLMs (texto): Gemini, Gemma
                     ├── Modelos multimodais (texto+imagem+áudio+vídeo): Gemini
                     ├── Modelos de difusão (imagem/vídeo): Imagen, Veo
```

- **LLM é um SUBSET de foundation model** — nem todo foundation model é de linguagem.
- **ML tradicional (discriminativo):** classifica/predição (é spam? é fraude?). **GenAI:** gera conteúdo novo.

### 2.2 Foundation Models

- Modelos pré-treinados em **enormes quantidades de dados** e que podem ser **adaptados** para várias tarefas (não são treinados para uma tarefa única).
- Características: pré-treinados, grandes, generalistas, adaptáveis, servem de base.
- **Base vs adaptado:** o *foundation model* genérico pode ser ajustado por *prompt engineering*, *prompt tuning*, *fine-tuning* ou *RAG* — sem treinar do zero.

### 2.3 Conceitos-chave

| Conceito | Definição |
|---|---|
| **Token** | Unidade básica de texto que o modelo processa (subpalavra/pedaço de palavra). O custo e o limite de contexto são medidos em tokens. |
| **Context window** | Quantidade de tokens que o modelo consegue "ver" numa única chamada (ex.: Gemini 1.5/2.5: 1 milhão de tokens). |
| **Prompt** | Entrada (instrução + contexto) que você dá ao modelo. |
| **Prompt engineering** | Técnica de escrever prompts para melhorar a saída **sem alterar os pesos do modelo**. |
| **Temperature** | Parâmetro de amostragem: **mais baixa** (ex.: 0,2) = determinístico/consistente; **mais alta** (ex.: 0,9) = criativo/variado. |
| **Top-K / Top-P** | Amostragem: restringem o conjunto de próximos tokens considerados (controle de diversidade). |
| **Embedding** | Vetor numérico que representa o significado de um texto — usado para busca semântica e RAG. |
| **Alucinação** | Modelo "inventa" informação plausível, porém falsa. |
| **Knowledge cutoff** | Data-limite do conhecimento de treino do modelo — ele não sabe eventos posteriores. |
| **Labeled vs unlabeled data** | Dados rotulados (com resposta esperada) alimentam aprendizado supervisionado; não rotulados, o não supervisionado. |
| **Zero-shot / Few-shot** | Zero-shot: tarefa sem exemplos. Few-shot: tarefa com alguns exemplos no prompt. |
| **Chain-of-thought (CoT)** | Pedir raciocínio passo a passo antes da resposta — melhora problemas complexos. |
| **ReAct** | Padrão "Reason + Act": raciocina, escolhe uma ação/tool, observa o resultado e repete. |

### 2.4 As 5 camadas do cenário GenAI (cai na prova)

```
Applications  (aplicações prontas: Gemini app, NotebookLM, Workspace)
Agents        (agentes: Conversational Agents, Agent Assist)
Platforms     (plataformas: Agent Platform/Vertex AI, Model Garden)
Models        (modelos: Gemini, Gemma, Imagen, Veo, + parceiros/open-source)
Infrastructure (infra: TPUs, GPUs, data centers do Google)
```

- **Infrastructure:** computação especializada (TPU, GPU) — vantagem de custo do Google.
- **Models:** os foundation models de texto/imagem/vídeo/áudio.
- **Platforms:** o meio de campo — quem **constrói** soluções.
- **Agents:** modelos + ferramentas + dados = agentes que executam tarefas.
- **Applications:** uso direto pelo usuário final (app, search, Workspace).

### 2.5 Modelos de fundação da Google (use cases)

| Modelo | Modalidade | Use case típico |
|---|---|---|
| **Gemini** | Multimodal (texto, imagem, áudio, vídeo, código) | Chat, resumo, análise, código, agentes — o carro-chefe |
| **Gemma** | Texto (open-source) | Modelos abertos para customização total |
| **Imagen** | Imagem | Geração e edição de imagens a partir de texto |
| **Veo** | Vídeo | Geração de vídeo a partir de texto/imagem |
| **Áudio (família Gemini)** | Áudio | Transcrição, síntese, entendimento de áudio |

**Critérios de seleção de modelo para o negócio:** modalidade necessária (texto, imagem, vídeo), tamanho do contexto, latência, custo, requisitos de privacidade/soberania de dados, necessidade de fine-tuning, idiomas.

### 2.6 Aprendizado de máquina — abordagens (no nível de conceito)

- **Supervisionado:** dados rotulados — "isso é fraude / não é fraude".
- **Não supervisionado:** dados não rotulados — o modelo encontra padrões (clustering).
- **Reinforcement learning (RL):** aprende por recompensa/feedback (base do RLHF — *reinforcement learning from human feedback*).

---

## 3. Ofertas de GenAI do Google Cloud (~35%)

> Domínio de MAIOR peso. Foque no nome e no "job" de cada produto.

### 3.1 Por que Google Cloud? (o que o exam guide pede)

- **Abordagem AI-first** e inovação contínua (pesquisa do Google alimenta os produtos).
- **Plataforma enterprise-ready:** responsável, segura, privada, confiável e escalável.
- **Ecossistema abrangente:** IA integrada em produtos do Google (Search, Workspace, YouTube, Android) e no Google Cloud.

### 3.2 Aplicações prontas (pre-built applications)

| Produto | O que é | Business value |
|---|---|---|
| **Gemini app** (e Gemini Advanced/Ultra) | Assistente de IA para consumidores/profissionais | Resumo, escrita, pesquisa, criação de imagens; assinatura paga com recursos avançados |
| **Gemini for Google Workspace** | IA integrada em Gmail, Docs, Sheets, Slides, Meet | Redige, resume, analisa e automatiza no fluxo de trabalho diário |
| **Gemini Enterprise** | Camada empresarial com segurança/governança | NotebookLM API, busca multimodal, agentes personalizados para a empresa |
| **NotebookLM** | Notebook com IA "grounded" nos seus documentos | Vira "especialista" no seu material; excelente para estudo/produtividade |
| **Gemini Enterprise for Customer Experience (CX)** | Agentes de atendimento (antes Customer Engagement Suite / CCAI) | Chat/voz de atendimento, assistência ao agente humano, insights de conversa |

### 3.3 Experiência do cliente (Customer Experience)

| Produto | Função |
|---|---|
| **Agent Search** | Busca empresarial com IA dentro dos seus dados (bases de conhecimento, intranet, e-commerce) |
| **Conversational Agents** | Criação de chatbots/virtual agents de conversa (texto e voz) sem código |
| **Agent Assist** | Assistente em tempo real para agentes humanos de call center (sugere respostas, resume) |
| **Conversational Insights** | Analisa conversas de atendimento para extrair insights (sentimento, tendências) |
| **Contact Center as a Service (CCaaS)** | Plataforma completa de contact center nativa do Google Cloud |

### 3.4 Ferramentas de desenvolvedor (developer tooling)

> ⚠️ **Nota de nomenclatura (Next '26):** **Vertex AI foi renomeado para Gemini Enterprise Agent Platform** (ou apenas **Agent Platform**). Alguns nomes mudaram — mas o "job" de cada ferramenta continua o mesmo.

| Ferramenta | "Job" |
|---|---|
| **Agent Platform** (ex-Vertex AI) | Plataforma unificada para modelos, GenAI e construção de agentes |
| **Model Garden** | Catálogo com 200+ modelos (Gemini, Gemma, parceiros, open-source) — descobrir, testar, customizar, implantar |
| **Agent Studio** (ex-Vertex AI Studio) | Experimentação e prototipagem de prompts/modelos; testar modelos Gemini antes de implantar |
| **Agent Platform AutoML** (ex-AutoML) | Treinar modelos customizados **sem escrever código** (low-code) |
| **Agent Search** (ex-Vertex AI Search / App Builder) | Busca e respostas "grounded" nos seus dados; apps de conversa sem código |
| **Agent Development Kit** | Framework modular (model-agnostic) para construir agentes complexos |
| **RAG Engine** | Conecta dados privados da empresa aos LLMs para reduzir alucinação |
| **Vector Search** | Armazenamento e busca de embeddings para apps de IA |
| **Gemini API / Google AI Studio** | API para developers (ai.google.dev) — experimentar Gemini rápido |
| **Colab / BigQuery** | Notebooks para dados/IA; BigQuery guarda e consulta dados que alimentam a IA |
| **Imagen / Veo / Gemma** | Geração de imagem, vídeo e modelos abertos |
| **Speech-to-Text / Text-to-Speech / Translation** | APIs de fala e tradução (125+ idiomas) |

**Regra de ouro do Domínio 2:**
- Quer **usar IA pronta** (escrever, resumir, pesquisar)? → **Gemini app / Workspace / NotebookLM**.
- Quer **escolher um modelo**? → **Model Garden**.
- Quer **experimentar prompts/modelos**? → **Agent Studio**.
- Quer **busca grounded nos dados da empresa**? → **Agent Search**.
- Quer **construir agente de conversa**? → **Conversational Agents**.
- Quer **treinar modelo próprio sem código**? → **Agent Platform AutoML**.
- Quer **preparar dados / analytics**? → **BigQuery**.

---

## 4. Técnicas para Melhorar a Saída dos Modelos (~20%)

### 4.1 Limitações dos foundation models (o problema)

| Limitação | O que é | Mitigação típica |
|---|---|---|
| **Alucinação** | Gera informação falsa com confiança | Grounding/RAG, citação de fontes, avaliação humana |
| **Knowledge cutoff** | Não sabe o que aconteceu depois do treino | Grounding com dados/tools, busca em tempo real |
| **Viés (bias)** | Reproduz preconceitos dos dados de treino | Responsible AI, avaliação de fairness, ajustes |
| **Output imprevisível / verboso** | Qualidade varia com o prompt | Prompt engineering, parâmetros de amostragem |
| **Custo/latência** | Contextos enormes custam caro | Modelos menores (Flash), compressão, caching |

### 4.2 As 4 "ferramentas de correção" — NÃO confunda

| Ferramenta | O que faz | Quando usar | Mexe nos pesos? |
|---|---|---|---|
| **Prompt engineering** | Melhora a instrução/exemplos dados ao modelo | Sempre que possível; primeiro passo | ❌ Não |
| **Grounding** | Conecta o modelo a **fontes confiáveis** (seus dados, Google Search) | Precisão + reduzir alucinação; conhecimento atual | ❌ Não |
| **RAG (Retrieval-Augmented Generation)** | Busca trechos relevantes em base vetorial e injeta no prompt | Conversar com **corpus próprio** (docs, manuais, base de conhecimento) | ❌ Não |
| **Fine-tuning** | **Treina mais** o modelo com exemplos do seu domínio | Adaptar **tom, estilo, vocabulário, formato** específicos do negócio | ✅ Sim |
| **Prompt tuning** | Ajusta um pequeno conjunto de "soft prompts" (vetores) | Alternativa mais barata ao fine-tuning | Parcial |

> 🎯 **Regra de prova:** "conversar com os documentos da empresa sem alucinar" → **RAG/grounding** (nunca fine-tuning). "Adaptar o tom/estilo/domínio com exemplos" → prompt engineering ou **fine-tuning**. "Reduzir alucinação sobre fatos/eventos recentes" → **grounding** com fontes confiáveis.

### 4.3 Parâmetros de amostragem (sampling parameters)

| Parâmetro | Baixo | Alto | Uso |
|---|---|---|---|
| **Temperature** | Determinístico, focado, factual | Criativo, variado, "aleatório" | Tarefas de precisão (extração, código) vs criatividade (storytelling, brainstorm) |
| **Top-P (nucleus sampling)** | Só os tokens mais prováveis | Mais tokens possíveis | Controle fino da diversidade |
| **Top-K** | Menos candidatos | Mais candidatos | Corte de candidatos por rank |

> 💡 **Dica de prova:** "resposta consistente e factual, mesma saída para mesmo input" → **temperature baixa**. "Quero respostas mais criativas e variadas" → **temperature alta**.

### 4.4 Prompt engineering (técnicas que caem)

1. **Seja claro e específico** — quanto mais contexto e instrução, melhor.
2. **Zero-shot** — "resuma este texto:" sem exemplos.
3. **Few-shot** — inclua 2–3 exemplos de saída esperada no prompt.
4. **Chain-of-thought (CoT)** — "pense passo a passo antes de responder" — melhora matemática/raciocínio.
5. **Persona/role** — "você é um especialista em compliance…".
6. **Formato de saída** — "responda em JSON / tabela / com citações".
7. **Estruturação** — seções, delimitadores (```, """), instruções no fim (menos sujeitas a esquecimento).
8. **Iteração** — refine com base na saída anterior (é um processo, não um tiro único).

---

## 5. Estratégias de Negócio para Soluções GenAI (~15%)

### 5.1 O que a prova cobra

Não é gestão genérica — é como **transformar GenAI em valor de negócio** com **responsabilidade, governança e ROI**, usando as ofertas do Google Cloud. Foco em decisão de liderança, não em detalhe técnico.

### 5.2 Passos de implementação de uma solução GenAI (framework típico)

1. **Identificar o problema de negócio** — GenAI não é "a solução procurando um problema". Comece pelo caso de uso de maior valor/viabilidade.
2. **Definir sucesso e métricas** — qualidade da saída (precisão, utilidade), KPIs de negócio (redução de tempo, custo, conversão) e métricas de custo do modelo (tokens, latência).
3. **Escolher o modelo e a abordagem** — pre-built (Gemini app/Workspace), Model Garden (pré-treinado), RAG/grounding, AutoML ou fine-tuning — do mais barato/rápido para o mais caro.
4. **Governar** — segurança, privacidade, conformidade e Responsible AI desde o início (não depois).
5. **Pilotar/avaliar** — POC com avaliação humana + métricas; iterar no prompt e no grounding antes de escalar.
6. **Escalar com monitoramento** — avaliação contínua de saída, drift, custo e experiência do usuário; plano de mudança (change management).

### 5.3 ROI e custo (o que raciocinar na prova)

- **Custo direto:** tokens (input+output), contexto grande, fine-tuning, infra (TPU/GPU). **Custo operacional:** avaliação humana, governança, monitoramento.
- **ROI:** benefício (tempo economizado, receita, experiência) ÷ custo total. O enunciado quase sempre dá a pista: *cost-effective*, *reduce costs*, *time-to-market*.
- **Cenário típico:** "empresa quer melhorar atendimento ao cliente com custo baixo" → agentes/soluções **gerenciadas** (Conversational Agents + Agent Assist) em vez de construir modelo do zero.
- **Trade-off modelo maior × menor:** modelo maior = melhor qualidade, mais caro/lento. Modelo menor (Flash) = mais barato/rápido. Comece pelo modelo adequado à complexidade da tarefa.

### 5.4 Governança e segurança (SAIF)

O exam guide pede explicitamente o **Google Secure AI Framework (SAIF)** — os 6 princípios:

| Princípio SAIF | O que significa |
|---|---|
| **Expand strong security foundations** | Aplicar segurança de software de sempre aos sistemas de IA |
| **Extend detection and response** | Monitorar sistemas de IA como qualquer ativo crítico |
| **Automate defenses** | Automação de segurança em escala (agentes defensivos) |
| **Harmonize platform-level controls** | Controles consistentes em toda a plataforma |
| **Adapt controls to mitigate risks** | Ajustar controles aos novos riscos da IA (injeção de prompt, exfiltração de dados) |
| **Contextualize risks to business** | Traduzir risco técnico em risco de negócio |

- **Privacidade:** dados usados para treinar/adaptar podem conter PII — garantir consentimento, anonimização e governança de dados (Data Catalog, controle de acesso).
- **Injeção de prompt (prompt injection):** ataques que manipulam o modelo via input — um risco de segurança real a considerar na adoção.
- **Soberania de dados:** escolha de região/controles conforme regulamentação (LGPD, GDPR).

### 5.5 Adoção e mudança organizacional

- GenAI muda **papéis e processos** — plano de treinamento e comunicação reduz resistência.
- **Alinhamento com stakeholders:** caso de uso com patrocinador executivo, metas claras, métricas compartilhadas.
- **Escala responsável:** piloto → avaliação → expansão com monitoramento contínuo; nunca pular a governança para "ir mais rápido".

---

## 6. Tabelas de Conceitos

### 6.1 Termos que caem de verdade

| Termo | Resposta esperada na prova |
|---|---|
| **Foundation model** | Modelo pré-treinado e generalista, base para várias tarefas |
| **LLM** | Modelo de linguagem grande — **subset** de foundation model |
| **Multimodal** | Modelo que entende/gera mais de uma modalidade (texto, imagem, áudio, vídeo) |
| **Modelo de difusão** | Gera imagem/vídeo refinando ruído (Imagen, Veo) |
| **Token** | Unidade de texto; custo e contexto em tokens |
| **Context window** | Limite de entrada por chamada (Gemini 1.5/2.5: 1M tokens) |
| **Temperature** | Controle de criatividade/determinismo da amostragem |
| **Grounding** | Ancorar o modelo em fontes confiáveis (dados, Google Search) |
| **RAG** | Recuperação + geração: injeta trechos relevantes no prompt |
| **Embedding** | Vetor semântico; base de busca vetorial (Vector Search) |
| **Alucinação** | Saída falsa e confiante; mitigar com grounding/RAG/avaliação |
| **Agente** | Modelo + ferramentas + dados para executar tarefas (razão + ação) |
| **Fine-tuning** | Treino adicional com dados do domínio — mexe nos pesos |
| **Prompt tuning** | Ajusta só "soft prompts" — mais barato que fine-tuning |
| **Zero-shot / Few-shot** | Sem exemplos / com exemplos no prompt |
| **Chain-of-thought** | Raciocínio passo a passo em problemas complexos |
| **AutoML** | Treinar modelo sem código (low-code) |
| **SAIF** | Google Secure AI Framework — 6 princípios de segurança de IA |

### 6.2 "Job" de cada produto Google (DECORE — domínio de 35%)

| Cenário | Produto |
|---|---|
| Assistente de IA para o dia a dia (escrever, resumir) | **Gemini app / Gemini Advanced** |
| IA dentro do Gmail, Docs, Meet | **Gemini for Google Workspace** |
| IA grounded nos SEUS documentos | **NotebookLM** |
| Escolher/testar/deploy de modelos | **Model Garden** |
| Experimentar prompts e modelos (playground) | **Agent Studio** (ex-Vertex AI Studio) |
| Busca empresarial grounded nos seus dados | **Agent Search** (ex-Vertex AI Search) |
| Chatbot/agente de conversa sem código | **Conversational Agents** |
| Assistir agente humano de call center ao vivo | **Agent Assist** |
| Análise de conversas de atendimento | **Conversational Insights** |
| Plataforma unificada de modelos+GenAI+agentes | **Agent Platform** (ex-Vertex AI) |
| Treinar modelo customizado sem código | **Agent Platform AutoML** |
| Conectar dados privados ao LLM (menos alucinação) | **RAG Engine** |
| Armazenar/buscar embeddings | **Vector Search** |
| Gerar imagens | **Imagen** |
| Gerar vídeos | **Veo** |
| Modelos abertos para customização | **Gemma** |
| Dados estruturados/analytics que alimentam IA | **BigQuery** |
| Fala/texto e tradução (APIs) | **Speech-to-Text / Text-to-Speech / Translation** |

### 6.3 Como o modelo "pensa" — fluxo de uma chamada

```
Prompt (instrução + contexto + exemplos)
   ↓
Tokenização (texto → tokens) + Embedding (significado → vetor)
   ↓
LLM (rede neural, camadas de atenção) → gera tokens candidatos
   ↓
Amostragem (temperature, top-k, top-p) → escolhe o próximo token
   ↓
Saída decodificada (tokens → texto/imagem/vídeo)
```

### 6.4 Agentes — o que basta saber para a prova

- **Agente = modelo + ferramentas (tools) + dados/contexto.** Executa tarefas com um "loop": raciocina → decide ação → usa ferramenta → observa resultado → repete.
- **Ferramentas/Extensões:** APIs, funções, busca, bases de dados.
- **Agentes vs aplicações:** aplicações são estáticas; agentes **tomam ações** (chamam APIs, atualizam dados).
- Produtos: **Conversational Agents**, **Agent Assist**, **Agent Development Kit**, **Agent Studio**.
- **Gemini Enterprise Agent Platform** (pós Next '26) é a plataforma unificada para construir, escalar, governar e otimizar agentes empresariais.

---

## 7. IA Responsável (Responsible AI)

### 7.1 Por que cai

Responsible AI é um **requisito explícito do Domínio 4** e aparece em cenários de qualquer domínio. A Google tem **7 princípios de IA** públicos e um framework de avaliação do Vertex AI/Agent Platform.

### 7.2 Os 7 princípios de IA da Google (visão geral)

1. Ser socialmente benéfica
2. Evitar criar ou reforçar viés injusto
3. Ser construída e testada com segurança
4. Ser responsável perante as pessoas
5. Incorporar privacidade por design
6. Defender altos padrões de excelência científica
7. Disponibilizada para usos que estejam de acordo com esses princípios

### 7.3 Práticas na prática (o que a prova espera)

| Prática | Ação |
|---|---|
| **Fairness / viés** | Avaliar o modelo em grupos diferentes; mitigar viés de dados e de amostragem |
| **Transparência** | Deixar claro quando o conteúdo é gerado por IA; explicabilidade |
| **Privacidade** | Minimização de dados, consentimento, proteção de PII |
| **Segurança** | Proteção contra usos nocivos, injeção de prompt, conteúdo tóxico |
| **Avaliação contínua** | Avaliação humana + métricas automáticas antes de lançar e durante a operação |
| **Accountability** | Responsável definido pelo sistema de IA; trilha de decisão |

### 7.4 Ferramentas

- **Evaluation Service (Vertex AI / Agent Platform):** avaliação automática + humana de modelos (safety, groundedness, utilidade).
- **Datalabels / anotação:** dados rotulados para avaliar e melhorar.
- **Filtros de segurança:** bloqueio de conteúdo violento, de ódio, sexual e perigoso por categoria.
- **Data Governance (Data Catalog, IAM, VPC-SC):** controlar quem acessa o quê.

> 🎯 **Dica de prova:** cenário com "dados sensíveis de clientes" → privacidade + controle de acesso + mínimos dados. Cenário com "modelo responde errado sobre clientes" → avaliação de groundedness/alucinação + RAG. Cenário com "respostas preconceituosas" → avaliação de fairness + mitigação de viés.

---

## 8. Modelos Gemini e Vertex AI (2.x)

> Contexto 2026: a família Gemini evolui rápido. No Next '26 o portfólio passou a incluir **Gemini 3.x** e a plataforma virou **Gemini Enterprise Agent Platform** (ex-Vertex AI). Os conceitos abaixo (1.5/2.x) seguem no *study guide* como base — e são os mais citados em material de prova.

### 8.1 Família Gemini (texto/multimodal)

| Modelo | Perfil | Destaques |
|---|---|---|
| **Gemini 1.5 Flash** | Rápido e barato, baixa latência | Multimodal, 1M de tokens de contexto, uso em larga escala |
| **Gemini 1.5 Pro** | Equilíbrio qualidade/velocidade | Raciocínio, código, multimodal; contexto longo |
| **Gemini 2.0 Flash** | Nova geração de velocidade | Nativo para **ferramentas e agentes** (function calling), multimodal em tempo real, menor custo |
| **Gemini 2.5 Pro** | Flagship de raciocínio profundo | "Thinking" antes de responder, excelente em matemática/código, 1M+ tokens |
| **Gemini 2.5 Flash** | Rápido com *thinking* opcional | Custo baixo com qualidade alta; bom para agentes |
| **Gemini 3 / 3.5 (novo, 2026)** | Sucessor, no Agent Platform | Modelos mais recentes via **Model Garden** (ver página oficial) |

**Como escolher (raciocínio de prova):**
- **Custo/latência crítica, tarefa simples** → **Flash** (1.5/2.0/2.5 Flash).
- **Raciocínio complexo, código, matemática** → **2.5 Pro**.
- **Agentes/tools, uso de ferramentas em tempo real** → **2.0 Flash / 2.5 Flash**.
- **Qualidade máxima, orçamento maior** → **2.5 Pro** (ou Gemini 3.x no 2026).

### 8.2 Vertex AI / Agent Platform — por que cai

| Recurso | Papel na prova |
|---|---|
| **Model Garden** | Descobrir e escolher modelos (Gemini, Gemma, Imagen, Veo, parceiros, open-source) |
| **Agent Studio** | Playground de prompts; testar/ajustar modelos sem deploy |
| **Agent Platform AutoML** | Treinar sem código |
| **Agent Search** | Apps de busca e chat grounded nos dados |
| **RAG Engine / Vector Search** | Grounding e busca semântica |
| **Evaluation Service** | Avaliar qualidade, segurança e groundedness |
| **Bare-metal / GKE / Vertex Training + TPUs/GPUs** | Treino customizado em escala (fora do foco do líder, mas aparece como "custo/valor") |

> 💡 **Mantra:** na prova de líder, Vertex AI/Agent Platform aparece como "a forma **gerenciada**, **escalável** e **segura** de levar GenAI para produção" — a resposta certa quase sempre evita montar infraestrutura própria.

---

## 9. Cenários Práticos de Prova

### 9.1 Guia rápido "qual resposta?"

| Palavra-chave no enunciado | Resposta esperada |
|---|---|
| Reduzir alucinação / resposta sobre documentos internos | **Grounding / RAG** |
| Dados próprios da empresa (manuais, PDFs, base de conhecimento) | **RAG / Agent Search / NotebookLM** |
| Adaptar tom/estilo/vocabulário do negócio | **Prompt engineering** → depois **fine-tuning** |
| Fatos/eventos recentes (depois do treino) | **Grounding** (busca/fontes confiáveis) |
| Precisão e consistência (mesma resposta sempre) | **Temperature baixa** |
| Criatividade / brainstorm / variação | **Temperature alta** |
| Chatbot de atendimento sem código | **Conversational Agents** |
| Melhorar produtividade do agente humano de call center | **Agent Assist** |
| Busca empresarial grounded | **Agent Search** |
| Escolher modelo certo para a tarefa | **Model Garden** |
| Treinar modelo sem saber programar | **AutoML** |
| Gerar imagens/vídeos | **Imagen / Veo** |
| Modelos abertos (open-source) | **Gemma** |
| IA dentro de Gmail/Docs/Meet | **Gemini for Workspace** |
| IA grounded nos seus documentos de estudo | **NotebookLM** |
| Riscos de segurança da IA (injeção de prompt, vazamento) | **SAIF / segurança de plataforma** |
| Dados sensíveis de clientes | **Privacidade, controle de acesso, mínimos dados** |
| Menor custo operacional, menor tempo de entrega | **Soluções gerenciadas/pre-built** |
| Responsável definido pelo sistema / explicabilidade | **Accountability / transparência** |

### 9.2 Cenário-modelo com raciocínio

> **Cenário:** "Uma seguradora quer que seus corretores consultem a apólice e as cláusulas de milhões de documentos e respondam dúvidas dos clientes com precisão, sem inventar regras. Orçamento limitado, sem equipe de ML."

**Raciocínio:** os dados estão nos próprios documentos → precisa de **grounding/RAG**, não de fine-tuning (não há estilo a adaptar). Sem equipe de ML + orçamento limitado → solução **gerenciada**, sem treinar modelo. Resposta: **Agent Search / RAG com base nos documentos** (ex.: Agent Search + RAG Engine no Agent Platform), com **avaliação** de groundedness. Não é: treinar modelo do zero, usar só o Gemini app sem os documentos, nem fine-tune sem necessidade.

### 9.3 Decisões frequentes (o que eliminar logo)

1. ❌ "Treinar/reescrever um modelo do zero" — caro e desnecessário (use foundation model).
2. ❌ "Fine-tuning para resolver alucinação sobre fatos/dados" — o certo é grounding/RAG.
3. ❌ "Montar infraestrutura de servidores/GPUs próprios" — use plataforma gerenciada.
4. ❌ "Aplicar IA sem avaliar risco/privacidade" — responsible AI é requisito.
5. ❌ "Modelo maior sempre" — considere custo/latência (Flash vs Pro).
6. ❌ "Construir tudo do zero quando existe aplicação pronta" — pre-built primeiro.

---

## 10. Erros Comuns

1. **Confundir RAG com fine-tuning** — RAG injeta contexto no prompt (não mexe nos pesos); fine-tuning treina mais o modelo. Para "responder sobre meus documentos" → RAG.
2. **Achar que LLM = foundation model** — LLM é um **subset** (só linguagem); foundation model inclui imagem, vídeo, multimodal.
3. **Trocar os produtos** — Model Garden (escolher modelo) × Agent Studio (experimentar prompt) × Agent Search (busca grounded) × Conversational Agents (chatbot). O nome é metade da questão.
4. **Temperature ao contrário** — alta = criativo/variado; baixa = consistente/factual.
5. **Ignorar responsible AI** — viés, privacidade e segurança aparecem em cenários de todos os domínios.
6. **Achar que precisa de código** — a prova é de **decisão de negócio**; escolha da solução, não implementação.
7. **Subestimar o Domínio 2 (35%)** — é o maior; decore o "job" dos produtos, inclusive os renomeados no Next '26.
8. **Modelo maior "sempre"** — custo/latência importam; o enunciado costuma dar a pista de *cost-effective*.
9. **Ignorar knowledge cutoff** — o modelo não sabe o que é recente; grounding resolve.
10. **Não validar com sample questions oficiais** — a prova usa estilo próprio; treine com o material da Google.

---

## 11. Estratégia de Prova e Dicas

1. **Leia a última frase primeiro** — o que a questão realmente pergunta (o resto é cenário).
2. **Identifique a "palavra-chave"** — alucinação, dados próprios, custo, privacidade, velocidade, atendimento, treino sem código…
3. **Elimine distratores do estilo "Google-like"** — a certa é a mais **gerenciada, responsável, cost-effective e alinhada ao caso de uso**.
4. **Múltiplas respostas:** marque **somente** o que a pergunta pede; nada de "a mais completa possível".
5. **Cuidado com absolutos** — NEVER/ALWAYS/ONLY, "treinar do zero", "sem exceção" quase nunca são a resposta.
6. **Gestão de tempo:** 90 min / ~50 questões ≈ **menos de 2 min por questão**. Deixe as longas para o final; não trave.
7. **Não precisa decorar preços de tokens** — precisa entender a **lógica** de custo (contexto, modelo maior, fine-tuning).
8. **Revisão de renewal:** o certificado vale 3 anos; renove dentro da janela com o *renewal exam* (grátis) para não perder a credencial.
9. **Treino é grátis, prova é paga** — o learning path oficial no Cloud Skills Boost é gratuito (~7–8h); o exame custa US$ 99.
10. **Idioma:** faça em **PT-BR** se preferir, mas os **nomes dos produtos ficam em inglês** mesmo assim — estude os nomes.

> 💡 **Mantra final:** na prova do líder, a resposta certa quase sempre é a **mais gerenciada** (solução pronta ou plataforma), **que resolve exatamente o problema do enunciado** (RAG se falou de dados próprios; temperature baixa se falou de consistência) e **responsável/segura** (SAIF, privacidade, avaliação).

---

## 12. Recursos Oficiais de Estudo

| Recurso | Link |
|---|---|
| **Página oficial do exame** | https://cloud.google.com/learn/certification/generative-ai-leader |
| **Exam Guide (PDF oficial)** | https://services.google.com/fh/files/misc/generative_ai_leader_exam_guide_english.pdf |
| **Study Guide (PDF oficial)** | https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf |
| **Learning Path oficial (GRÁTIS, ~7–8h)** | https://www.cloudskillsboost.google/paths/1951 |
| **Sample Questions (oficiais)** | https://forms.gle/soztS7Q74AXBncATA |
| **Cloud Skills Boost (hub de cursos)** | https://www.cloudskillsboost.google/ |
| **Agendamento da prova (Pearson VUE)** | https://www.pearsonvue.com/ |
| **Documentação Gemini/Agent Platform** | https://cloud.google.com/docs |
| **Model Garden** | https://console.cloud.google.com/agent-platform/model-garden |
| **IA Responsável (Google AI Principles)** | https://ai.google/responsibility |
| **SAIF (Secure AI Framework)** | https://cloud.google.com/security/ai |
| **Simulado deste repo** | `index.html` (25 questões) |
| **Slides de revisão** | `estudo.html` |
| **Cola sheet** | `quickref.md` |
| **Labs educacionais** | `labs/` |
| **Anotações de prova do time** | https://github.com/rodolfoov/certificacoes |

---

> **Bons estudos!** A Generative AI Leader é a porta de entrada de IA mais rápida do mercado (~10–20h). Domine os 4 pilares na ordem de peso: **produtos do Google (35%)**, **fundamentos de GenAI (30%)**, **técnicas de saída (20%)** e **estratégia/responsável (15%)** — e treine com as sample questions oficiais antes de agendar.

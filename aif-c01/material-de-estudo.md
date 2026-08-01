# Guia de Estudo — AWS Certified AI Practitioner (AIF-C01)

> **Certificação:** AWS Certified AI Practitioner (AIF-C01)
> **Nível:** Foundational (não exige experiência prévia; recomendado até 6 meses de exposição a IA/ML na AWS)
> **Duração da prova:** 90 minutos
> **Número de questões:** 65 (50 valem nota + 15 não pontuadas)
> **Nota de corte:** 700 / 1000 (escala 100–1000 · modelo de pontuação compensatório — não precisa passar em cada domínio)
> **Custo:** US$ 100
> **Validade:** 3 anos (renovada automaticamente ao passar na MLA-C01)
> **Idioma:** Inglês, **Português (Brasil)**, Japonês, Coreano, Chinês, Espanhol, etc.
> **Pré-requisito:** Nenhum. CLF-C02 recomendado (não obrigatório) — padrão da trilha do time.

> ⚠️ **Nota de consistência:** o guia oficial atual (2026) define a prova com **5 domínios**. Materiais antigos (inclusive a `trilhas/trilha-aws.md`) listavam uma divisão de 4 domínios (24/28/34/14) — **desatualizada**. Os pesos abaixo refletem o *Exam Guide* oficial (docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/).

---

## Índice

1. [Visão Geral e Domínios da Prova](#1-visão-geral-e-domínios-da-prova)
2. [Fundamentos de IA e ML (20%)](#2-fundamentos-de-ia-e-ml-20)
3. [Fundamentos de IA Generativa (24%)](#3-fundamentos-de-ia-generativa-24)
4. [Aplicações de Foundation Models (28%)](#4-aplicações-de-foundation-models-28)
5. [Diretrizes para IA Responsável (14%)](#5-diretrizes-para-ia-responsável-14)
6. [Segurança, Conformidade e Governança para IA (14%)](#6-segurança-conformidade-e-governança-para-ia-14)
7. [Tabela de Serviços AWS de IA/ML](#7-tabela-de-serviços-aws-de-aiml)
8. [Cenários Práticos de Prova](#8-cenários-práticos-de-prova)
9. [Erros Comuns](#9-erros-comuns)
10. [Estratégia de Prova](#10-estratégia-de-prova)
11. [Recursos Oficiais de Estudo](#11-recursos-oficiais-de-estudo)

---

## 1. Visão Geral e Domínios da Prova

A AIF-C01 valida a **compreensão conceitual** de IA, ML e IA generativa no contexto AWS — **sem exigir que você construa, treine ou implante modelos**. O candidato alvo *usa*, mas não necessariamente *constrói*, soluções de IA na AWS (perfil: analista de negócios, produto, marketing, vendas, suporte de TI).

| Domínio | Peso |
|---------|------|
| **1. Fundamentos de IA e ML** (Fundamentals of AI and ML) | 20% |
| **2. Fundamentos de IA Generativa** (Fundamentals of GenAI) | 24% |
| **3. Aplicações de Foundation Models** (Applications of Foundation Models) | 28% |
| **4. Diretrizes para IA Responsável** (Guidelines for Responsible AI) | 14% |
| **5. Segurança, Conformidade e Governança para soluções de IA** (Security, Compliance, and Governance for AI Solutions) | 14% |

**Tipos de questão (formato oficial):**
- **Múltipla escolha** — 1 resposta correta + 3 distratores
- **Múltiplas respostas** — 2+ respostas corretas entre 5+ opções (sem crédito parcial: acerte todas)
- **Ordenação** — colocar 3–5 respostas na ordem correta
- **Associação (matching)** — parear respostas com 3–7 prompts

**Regras de pontuação:** questões não respondidas contam como incorretas; não há penalidade por chutar (responda sempre). 15 questões não pontuadas (pré-teste) aparecem misturadas às 50 que valem nota — você não sabe quais são. Pontuação escalada de 100 a 1000; **mínimo 700**.

> ⚠️ **Regra de ouro para cenários:** identifique a **palavra-chave** no enunciado (ex.: "customizar sem retreinar", "responder com base em documentos da empresa", "filtrar conteúdo ofensivo", "extrair texto de PDF", "entendimento de linguagem natural") e escolha a opção que resolva **exatamente** esse problema. Leia o requisito **não-funcional** (custo, latência, compliance, privacidade) — é ele que elimina alternativas.

---

## 2. Fundamentos de IA e ML (20%)

### 2.1 Terminologia (memorize)

| Termo | Definição |
|---|---|
| **IA (AI)** | Campo amplo: máquinas simulando capacidades humanas (raciocínio, percepção, linguagem) |
| **ML** | Subconjunto da IA: algoritmos que **aprendem padrões a partir de dados** sem programação explícita |
| **Deep Learning** | Subconjunto do ML baseado em **redes neurais** com muitas camadas |
| **Generative AI (GenAI)** | Categoria do deep learning que **gera novo conteúdo** (texto, imagem, áudio, código) |
| **Agentic AI** | IA que **age de forma autônoma** em direção a um objetivo, usando ferramentas e orquestração |
| **LLM** | Modelo de linguagem de grande escala, baseado em **transformers**, com bilhões de parâmetros |
| **Modelo** | Algoritmo treinado que recebe entrada e produz saída (predição) |
| **Treinamento (training)** | Fase em que o modelo ajusta parâmetros a partir dos dados |
| **Inferência (inferencing)** | Fase em que o modelo treinado faz predições sobre novos dados |
| **Bias** | Desvio sistemático nos dados ou no modelo que prejudica grupos |
| **Fairness** | Ausência de viés injusto entre grupos demográficos |
| **Fit** | Relação do modelo com os dados: *underfit* (não aprendeu) × *overfit* (decorou o treino) |
| **Computer Vision** | IA para interpretar imagens e vídeos |
| **NLP** | IA para entender e processar linguagem humana |

**Hierarquia:** IA ⊃ ML ⊃ Deep Learning ⊃ GenAI. GenAI e agentic AI são sub-áreas do deep learning/IA.

### 2.2 Tipos de aprendizado (cai na prova)

| Tipo | Característica | Exemplo |
|---|---|---|
| **Supervisionado** | Dados **rotulados** (label); modelo aprende entrada→saída | Classificação, regressão |
| **Não supervisionado** | Dados **sem rótulos**; modelo descobre padrões/grupos | Clustering, segmentação |
| **Reinforcement learning** | Agente aprende por **tentativa e erro** com recompensas | Robótica, jogos, recomendações |

**Técnicas de ML:** **regressão** (prever valor numérico), **classificação** (prever categoria), **clustering** (agrupar dados semelhantes).

### 2.3 Tipos de dados e inferência

**Tipos de dados:** rotulados × não rotulados · tabulares (tabela) · séries temporais · imagem · texto · estruturados (banco) × não estruturados (PDF, áudio, imagem).

**Tipos de inferência:** **batch** (lote, agendada, sem resposta imediata) · **tempo real** (baixa latência, online) · **assíncrona** (fila/processamento posterior) · **serverless** (escala automática, pague por uso).

### 2.4 Ciclo de vida de ML (pipeline) e MLOps

```
Coletar dados → Explorar/analisar → Preparar (feature engineering) → Treinar → Avaliar → Implantar → Monitorar/retreinar
```

- **MLOps** = práticas de operação de ML: experimentação, processos repetíveis, sistemas escaláveis, monitoramento de modelo, **retreino**, gestão de dívida técnica, prontidão de produção.
- **Fontes de modelos:** pré-treinados open source × customizados treinados do zero.
- **Uso em produção:** API gerenciada (Bedrock, SageMaker endpoint) × API self-hosted (infra própria).
- **Serviços por estágio (2026):** Amazon Bedrock, Amazon Q, QuickSight, Kiro, SageMaker AI.

### 2.5 Métricas de modelo e negócio

| Métrica | O que mede |
|---|---|
| **Accuracy** | Proporção de predições corretas no total |
| **Precision** | Das predições positivas, quantas eram realmente positivas (falsos positivos pesam) |
| **Recall** | Das positivas reais, quantas o modelo capturou (falsos negativos pesam) |
| **F1 Score** | Média harmônica entre precisão e recall |
| **Métricas de negócio** | Custo por usuário, custo de desenvolvimento, feedback de cliente, **ROI** |

### 2.6 ML tradicional × Foundation Model

- **ML tradicional (SageMaker):** dados tabulares/estruturados, explicabilidade exigida, restrição regulatória, predição determinística, custo menor em escala.
- **Foundation Model (Bedrock):** geração de conteúdo (texto/imagem/áudio), linguagem natural, tarefas abertas (resumo, geração), contexto não estruturado.
- **Regra:** resposta esperada é **predição sobre dados estruturados** → ML tradicional. É **conteúdo novo/livre** → FM.

---

## 3. Fundamentos de IA Generativa (24%)

### 3.1 Conceitos-chave (memorize)

| Conceito | Definição |
|---|---|
| **Foundation Model (FM)** | Modelo grande pré-treinado (base) que pode ser reutilizado/customizado para várias tarefas |
| **LLM (Large Language Model)** | FM de texto baseado em transformers (ex.: Claude, Titan, Llama) |
| **Transformer** | Arquitetura de rede neural por trás dos LLMs (mecanismo de atenção) |
| **Token** | Unidade mínima de texto processada (palavra, parte de palavra ou caractere) |
| **Chunking** | Divisão de documentos grandes em pedaços menores antes de processar/armazenar |
| **Embedding** | Vetor numérico que representa o **significado/semântica** de um texto |
| **Vector database** | Banco que armazena e busca embeddings por similaridade |
| **Context window** | Quantidade máxima de tokens que o modelo considera em uma entrada |
| **Prompt engineering** | Técnicas de formular instruções para obter a saída desejada |
| **Modelo multimodal** | Processa mais de um tipo de entrada (texto, imagem, áudio, vídeo) |
| **Diffusion model** | Modelo que gera imagens a partir de ruído (treinado para "desruidificar") |
| **Context engineering** | Gestão do contexto que entra no modelo (o que incluir, ordem, tamanho) |

### 3.2 Modelo de cobrança por token (cai na prova)

- Custo de inferência = **tokens de entrada + tokens de saída**.
- Quanto mais tokens, maior latência e maior custo. **Prompt caching** reduz custo de entradas repetidas.
- Modelos maiores = mais caros e lentos; modelos menores = mais baratos e rápidos (às vezes suficientes para a tarefa).
- **Provisioned throughput** (capacidade dedicada) × **on-demand** (pay-per-token) = trade-off de custo.

### 3.3 Capacidades e limitações da GenAI

**Vantagens:** adaptabilidade, capacidade de conversação, geração de conteúdo, automação, escalabilidade.

**Limitações (cobradas):**
- **Alucinação (hallucination):** gera conteúdo plausível mas falso
- **Não determinismo:** a mesma entrada pode gerar saídas diferentes
- **Interpretabilidade limitada:** difícil explicar o porquê da resposta
- **Imprecisão:** pode errar fatos, números e citações

**Métricas de negócio para apps de GenAI:** ROI, eficiência, taxa de conversão, receita média por usuário, acurácia, valor de vida do cliente (CLV), satisfação do usuário.

### 3.4 Critérios para selecionar modelos GenAI

Tipo do modelo · requisitos de performance · capacidades (multimodal?) · restrições · **compliance** · **custo** · **latência** · complexidade · idiomas suportados · tamanho da janela de contexto.

### 3.5 Infraestrutura AWS para GenAI (2026)

| Serviço | Papel |
|---|---|
| **Amazon Bedrock** | Serviço gerenciado de **foundation models** (API de FMs, Knowledge Bases, Agentes, Guardrails, Avaliação) — o serviço central da prova |
| **Amazon SageMaker AI** | Plataforma completa de ML (notebooks, treino, endpoints) |
| **SageMaker JumpStart** | Modelos pré-treinados prontos para experimentar/implementar |
| **Amazon Q** | Assistente generativo da AWS para negócios e desenvolvedores |
| **Amazon Nova** | Família de modelos de fundação da AWS (disponíveis no Bedrock) |
| **Kiro** | Plataforma/assistente de geração de conteúdo com IA da AWS |
| **Strands Agents / Bedrock AgentCore** | Desenvolvimento e identidade de agentes de IA |

**Vantagens de serviços gerenciados AWS:** acessibilidade, menor barreira de entrada, eficiência, custo-benefício, velocidade de entrega, segurança e conformidade.

### 3.6 Fundamentos de agentic AI

- **Agente de IA:** sistema que usa um FM + ferramentas + orquestração para cumprir tarefas de múltiplos passos de forma autônoma.
- **Padrões:** sistemas multi-agente, **MCP (Model Context Protocol)** — protocolo que conecta agentes a sistemas externos/ferramentas, comunicação entre agentes, gestão de memória, uso de ferramentas (tool use), orquestração de workflows.

---

## 4. Aplicações de Foundation Models (28%)

> Domínio mais pesado da prova (28%). Concentre a maior parte do tempo aqui.

### 4.1 Seleção de Foundation Models

Critérios: **custo**, **modalidade** (texto/imagem/áudio/vídeo), **latência**, **multilíngue**, **tamanho do modelo**, complexidade, customização necessária, **tamanho de entrada/saída**, **prompt caching**.

**Parâmetros de inferência (cai SEMPRE):**
- **Temperature:** controla a **aleatoriedade/criatividade**. Baixa (ex.: 0) = determinístico, focado; alta (ex.: 1) = criativo e variado.
- **Top-p (nucleus sampling):** amostra entre os tokens mais prováveis cuja probabilidade acumulada atinge `p`.
- **Top-k:** considera apenas os `k` tokens mais prováveis a cada passo.
- **Max tokens (input/output length):** limita o tamanho da resposta.

### 4.2 RAG — Retrieval Augmented Generation (o conceito que mais cai)

**RAG** = combina o FM com **recuperação de dados externos** na hora da consulta: o sistema busca os documentos relevantes em uma base e injeta o contexto no prompt antes de gerar a resposta. O modelo **não é retreinado**.

```
Pergunta → busca por similaridade em embeddings → trechos relevantes (contexto)
        → prompt = pergunta + contexto → FM gera resposta "grounded" (com fonte)
```

**Quando usar RAG (vs fine-tuning):**
- Dados que mudam com frequência (catálogos, políticas, documentos internos)
- Conteúdo proprietário/privado que precisa de citação (fonte)
- Quando se quer **atualidade** e **reduzir alucinação** com respostas baseadas em fontes
- Sem custo de retreino — custo é de busca + tokens de contexto

**Implementação AWS:** **Amazon Bedrock Knowledge Bases** + vector database para embeddings (**Amazon OpenSearch Service**, **Aurora**, **Neptune**, **RDS for PostgreSQL**).

### 4.3 Prompt engineering

| Técnica | Descrição |
|---|---|
| **Zero-shot** | Instrução única, sem exemplos |
| **One-shot** | Instrução + 1 exemplo |
| **Few-shot** | Instrução + alguns exemplos (melhora formato/tom) |
| **Chain-of-thought (CoT)** | Pede raciocínio passo a passo antes da resposta final |
| **Prompt template** | Modelo de prompt reutilizável com variáveis |
| **Negative prompt** | Instrui o que **não** fazer/excluir |
| **Contexto + instrução** | Fornecer contexto relevante e instrução clara e específica |

**Boas práticas:** especificidade e concisão, experimentação, guardrails, descoberta (iterar), prompt versioning com **Amazon Bedrock Prompt Management**.

**Riscos (cai na prova):** **exposição** (vazamento de dados/prompts), **envenenamento** (poisoning de dados de treino/contexto), **sequestro** (hijacking — instruções injetadas desviam o modelo), **jailbreak** (contornar restrições de segurança).

### 4.4 Fine-tuning e treinamento de FMs

| Abordagem | O que muda no modelo | Custo | Quando usar |
|---|---|---|---|
| **Prompt engineering** | Nada | Baixo | Sempre a 1ª tentativa |
| **RAG** | Nada (adiciona contexto na consulta) | Médio | Conhecimento proprietário/atualizável, citação |
| **Fine-tuning** | Ajusta **pesos** em dados rotulados da tarefa | Alto | Especialização de tom/formato/domínio (ex.: classificação) |
| **Continuous pre-training** | Treina mais em texto não rotulado do domínio | Alto | Adaptação profunda a domínio (jurídico, médico) |
| **Distillation** | Modelo menor "aprende" do maior | Médio | Reduzir custo/latência mantendo qualidade |

**Elementos do treinamento:** pre-training (dados não rotulados em massa) → fine-tuning → avaliação → deploy → feedback.

**Preparação de dados para fine-tuning:** curadoria, governança, tamanho, **rotulagem**, representatividade, **RLHF (Reinforcement Learning from Human Feedback)** — ajuste com feedback humano.

### 4.5 Avaliação de FMs

- **Métodos:** avaliação com humano no loop (human-in-the-loop), datasets de benchmark, **Amazon Bedrock Model Evaluation**.
- **Métricas:** **ROUGE** (resumo — compara com referência), **BLEU** (tradução), **BERTScore** (similaridade semântica), **LLM-as-a-judge** (um LLM avalia outro).
- **Avaliação de aplicações:** sucesso da tarefa (RAG, agentes, workflows), **taxa de conclusão da tarefa**, satisfação do usuário, **custo por interação**.

### 4.6 Agentes e custo de customização

- **Agentes (Bedrock Agents):** conectam o FM a ferramentas/APIs, planejam e executam múltiplos passos, chamam Knowledge Bases e actions.
- **Custo de customização:** pre-training > fine-tuning > RAG > in-context learning > prompt. Escolha a solução mais barata que atinge o objetivo de negócio.

---

## 5. Diretrizes para IA Responsável (14%)

### 5.1 Características da IA responsável

| Característica | Descrição |
|---|---|
| **Bias (viés)** | Preconceito sistemático nos dados/modelo que prejudica grupos |
| **Fairness (equidade)** | Tratamento justo entre grupos demográficos |
| **Inclusivity** | Sistemas acessíveis e representativos |
| **Robustez** | Funciona bem diante de variações e adversários |
| **Safety (segurança)** | Sem saídas prejudiciais/perigosas |
| **Veracity (veracidade)** | Saídas verdadeiras e confiáveis (mitigar alucinação) |

### 5.2 Ferramentas de IA responsável

| Ferramenta | Função |
|---|---|
| **Amazon Bedrock Guardrails** | Filtra conteúdo tóxico/ofensivo (PII), aplica políticas de segurança nas respostas do FM |
| **Amazon SageMaker Clarify** | **Detecta e mede viés** em dados e modelos; explicabilidade (SHAP) |
| **SageMaker Model Monitor** | Monitora **drift** de dados/modelo em produção |
| **Amazon Augmented AI (A2I)** | Revisão **humana** de predições de baixa confiança |
| **SageMaker Model Cards** | Documentam o modelo: propósito, métricas, limitações, decisões |
| **Bedrock Model Evaluations** | Avalia modelos em viés, robustez, toxidez, alucinação |

### 5.3 Práticas responsáveis e riscos legais

- **Seleção de modelo:** considerar impacto ambiental/sustentabilidade, dados representativos e equilibrados, curadoria das fontes.
- **Características de datasets:** inclusividade, diversidade, fontes curadas, balanceamento.
- **Bias × variance:** overfitting (alta variância) × underfitting (alto viés); efeitos em grupos demográficos, imprecisão.
- **Riscos legais da GenAI:** **infração de propriedade intelectual**, saídas enviesadas, perda de confiança do cliente, risco ao usuário final, alucinação.
- **Transparência e explicabilidade:** preferir modelos explicáveis quando a decisão afeta pessoas; humano no loop; mecanismos de feedback do usuário; trade-off entre segurança e transparência.

---

## 6. Segurança, Conformidade e Governança para IA (14%)

### 6.1 Segurança de sistemas de IA

| Item | Descrição |
|---|---|
| **IAM** | Roles/policies/permissões com **menor privilégio** para acessar modelos e dados |
| **Criptografia** | **KMS** para dados em repouso; TLS/HTTPS em trânsito |
| **Amazon Macie** | Detecta **dados sensíveis (PII)** em buckets S3 |
| **AWS PrivateLink** | Acesso privado a serviços sem expor na internet |
| **Responsabilidade compartilhada** | AWS = segurança da nuvem (hardware/infra); Cliente = segurança na nuvem (dados, prompts, acesso) |
| **Bedrock AgentCore Identity / Policy** | Identidade e permissões de agentes |
| **Bedrock Guardrails** | Filtra entradas/saídas, bloqueia PII e conteúdo nocivo |
| **Prompt injection** | Ataque que injeta instruções maliciosas no prompt — defesa: guardrails, validação de entrada, output filtering |
| **Data lineage / catalogação** | Rastrear origem dos dados (proveniência) para auditoria |
| **Audit log** | Registrar interações com IA (CloudTrail) para auditoria e mitigação de vazamento |

**Mitigação de alucinação e grounding:** **RAG** (responder com base em fontes), **output validation**, **confidence scoring** (pontuação de confiança).

### 6.2 Governança e conformidade

| Serviço | Função |
|---|---|
| **AWS Config** | Conformidade de configuração ao longo do tempo |
| **Amazon Inspector** | Varre vulnerabilidades em EC2/containers |
| **AWS Audit Manager** | Automação de auditoria (evidências e controles) |
| **AWS Artifact** | Relatórios de conformidade (SOC, ISO, PCI, HIPAA) |
| **AWS CloudTrail** | Registro de chamadas de API (quem fez o quê) |
| **AWS Trusted Advisor** | Recomendações de boas práticas |

**Estratégias de governança de dados:** ciclo de vida dos dados, logging, **residência de dados**, monitoramento, observação, retenção.

**Protocolos de governança:** políticas, cadência de revisão, frameworks (ex.: **Generative AI Security Scoping Matrix**), padrões de transparência, treinamento da equipe.

---

## 7. Tabela de Serviços AWS de IA/ML

### 7.1 Serviços gerenciados de IA (AI services — sem treinar)

| Serviço | O que faz | Quando usar |
|---|---|---|
| **Amazon Bedrock** | FMs via API + Knowledge Bases, Agentes, Guardrails, Avaliação | Tudo que envolve LLM/GenAI |
| **Amazon Transcribe** | **Fala → texto** (STT) | Transcrição de áudio/reuniões/legendas |
| **Amazon Polly** | **Texto → fala** (TTS) | Narração, voz, acessibilidade |
| **Amazon Translate** | Tradução automática | Conteúdo multilíngue |
| **Amazon Comprehend** | **NLP**: sentimentos, entidades, tópicos, PII | Análise de texto, detecção de PII |
| **Amazon Rekognition** | **Visão computacional**: imagens, vídeos, faces | Moderação, busca em imagens, reconhecimento facial |
| **Amazon Lex** | **Chatbot** de voz/texto (mesmo motor da Alexa) | Assistentes virtuais, atendimento |
| **Amazon Textract** | **OCR**: extrai texto, tabelas, formulários de documentos | Processar PDFs, notas fiscais, contratos |
| **Amazon Kendra** | **Busca empresarial** inteligente (semântica) | Busca em documentos corporativos |
| **Amazon Personalize** | **Recomendações** personalizadas | E-commerce, conteúdo |
| **Amazon Forecast** | **Previsão de séries temporais** | Demanda, estoque |
| **Amazon A2I** | Revisão humana de predições de ML | Workflows com humano no loop |
| **Amazon Q** | Assistente generativo da AWS | IA conversacional para negócios/dev |
| **Amazon QuickSight Q** | BI com **perguntas em linguagem natural** | Análise de dados conversacional |

### 7.2 Serviços de ML (plataforma)

| Serviço | Função |
|---|---|
| **Amazon SageMaker AI** | Plataforma completa: notebooks, treinamento, tunagem, deploy, endpoints, monitoramento |
| **SageMaker JumpStart** | Modelos pré-treinados prontos (deploy em 1 clique) |
| **SageMaker Clarify** | Detecção de viés + explicabilidade |
| **SageMaker Model Monitor** | Monitoramento de drift |
| **SageMaker Model Cards** | Documentação de modelos |

### 7.3 Serviços de dados e governança (apoio)

**Analytics:** AWS Glue (ETL), Lake Formation (governança de data lake), Amazon Redshift (warehouse), Amazon EMR (big data), OpenSearch Service (busca + vector DB), Amazon Athena (consulta S3).

**Segurança:** IAM, KMS, Macie, Secrets Manager, PrivateLink, Artifact, Audit Manager, Config, Inspector, CloudTrail.

**Armazenamento/compute:** Amazon S3 (data lake/treino), S3 Glacier, Amazon EC2, AWS Lambda, Amazon CloudFront, Amazon VPC.

---

## 8. Cenários Práticos de Prova

### 8.1 "Qual serviço/abordagem usar?" — Guia rápido

| Palavra-chave no enunciado | Resposta esperada |
|---|---|
| Acessar foundation models / LLMs via API | **Amazon Bedrock** |
| Respostas com base nos documentos da empresa (sem retreinar) | **RAG** / **Bedrock Knowledge Bases** |
| Conhecimento que muda com frequência | **RAG** (não fine-tuning) |
| Especializar o modelo em tom/formato/domínio | **Fine-tuning** (SageMaker / Bedrock custom models) |
| Filtrar conteúdo tóxico/PII nas respostas | **Amazon Bedrock Guardrails** |
| Agente que usa ferramentas e executa múltiplos passos | **Amazon Bedrock Agents** / AgentCore |
| Treinar/implementar modelo próprio completo | **Amazon SageMaker AI** |
| Experimentar modelos pré-treinados rapidamente | **SageMaker JumpStart** |
| Fala → texto | **Amazon Transcribe** |
| Texto → fala | **Amazon Polly** |
| Tradução automática | **Amazon Translate** |
| Análise de sentimentos / entidades / PII em texto | **Amazon Comprehend** |
| Análise de imagens/vídeos/faces | **Amazon Rekognition** |
| Chatbot / assistente conversacional | **Amazon Lex** |
| Extrair texto de PDFs/notas fiscais (OCR) | **Amazon Textract** |
| Busca empresarial semântica | **Amazon Kendra** |
| Recomendações personalizadas | **Amazon Personalize** |
| Previsão de demanda/vendas (séries temporais) | **Amazon Forecast** |
| Revisão humana de predições de ML | **Amazon Augmented AI (A2I)** |
| Detectar viés em modelo | **SageMaker Clarify** |
| Monitorar drift de modelo em produção | **SageMaker Model Monitor** |
| Documentar o modelo (limitações, métricas) | **SageMaker Model Cards** |
| Assistente generativo para a empresa | **Amazon Q** |
| BI respondendo perguntas em linguagem natural | **Amazon QuickSight Q** |
| Armazenar embeddings para busca semântica | **OpenSearch Service / Aurora / Neptune / RDS-PG** |
| Avaliar modelos (qualidade das respostas) | **Amazon Bedrock Model Evaluation** |
| Proteger dados sensíveis no S3 | **Amazon Macie** |
| Criptografar dados de treino | **AWS KMS** |
| Auditar chamadas de API | **AWS CloudTrail** |
| Relatórios de conformidade | **AWS Artifact** |
| Verificar configuração/compliance de recursos | **AWS Config** |

### 8.2 Exemplos clássicos de cenário

1. **"Empresa tem milhares de PDFs de políticas e quer que o chatbot responda com base neles, citando a fonte, sem retreinar."** → **Bedrock Knowledge Bases (RAG)** + embeddings em vector DB.
2. **"Modelo precisa responder no tom da marca e em formato padronizado de e-mail, com dados rotulados."** → **Fine-tuning**.
3. **"Chatbot devolve conteúdo ofensivo ou expõe PII."** → **Bedrock Guardrails** (bloquear entradas/saídas).
4. **"Aplicação de e-commerce recomenda produtos por usuário."** → **Amazon Personalize**.
5. **"Extrair dados de notas fiscais digitalizadas."** → **Amazon Textract**.
6. **"Quer reduzir alucinação respondendo com base em fontes confiáveis."** → **RAG (grounding)** + validação de saída.

### 8.3 Erros comuns (não caia nesses)

1. **Confundir RAG com fine-tuning** — RAG muda o contexto na consulta (não toca nos pesos); fine-tuning ajusta os pesos do modelo.
2. **Achar que a mesma entrada sempre gera a mesma saída** — LLMs são **não determinísticos**.
3. **Confundir temperature** — baixa = determinístico; alta = criativo.
4. **Escolher SageMaker para tarefa que só precisa da API de um FM** — para FM pronto, o caminho é **Bedrock**; SageMaker é para treinar/gerenciar modelos.
5. **Ignorar alucinação como limitação** — é a limitação clássica cobrada.
6. **Esquecer a regra "mais barato e simples que resolve"** — prompt > RAG > fine-tuning em custo.
7. **Confundir Transcribe (fala→texto) com Polly (texto→fala).**
8. **Achar que Bedrock treina seus dados nos seus modelos** — por padrão os dados **não** são usados para treinar os FMs; use Guardrails + não envie dados sensíveis sem necessidade.
9. **Ignorar o requisito de compliance/privacidade** no cenário — é ele que decide RAG vs fine-tuning vs modelo de terceiros.
10. **Não responder questões em aberto** — questões não respondidas contam como incorretas; chute inteligente.

### 8.4 Estratégia de prova

1. **Leia a última frase** da questão primeiro (o que está sendo perguntado).
2. Identifique a **palavra-chave** (custos, latência, privacy, compliance, atualização dos dados).
3. Elimine opções que resolvem problema errado.
4. Em **múltiplas respostas**, marque somente o que a pergunta pede — sem crédito parcial.
5. Cuidado com **NEVER / ALWAYS / ONLY** — raramente são a resposta certa.
6. Reserve ~25–30% do tempo para revisão; responda todas as questões.

---

## 9. Erros Comuns (resumo rápido)

| Confusão | Correto |
|---|---|
| RAG × fine-tuning | RAG = contexto na consulta · fine-tuning = pesos |
| Transcribe × Polly | Transcribe = fala→texto · Polly = texto→fala |
| Bedrock × SageMaker | Bedrock = FMs gerenciados · SageMaker = plataforma de ML |
| Detecção de viés × monitoramento | Clarify = viés/explainability · Model Monitor = drift |
| Kendra × QuickSight Q | Kendra = busca corporativa · QuickSight Q = BI conversacional |
| Zero-shot × few-shot | Zero = sem exemplos · few = com exemplos |
| Guardrails × Clarify | Guardrails = filtra conteúdo (Bedrock) · Clarify = mede viés (SageMaker) |

---

## 10. Estratégia de Prova (checklist mental)

1. Leia a última frase → identifique o objetivo.
2. Encontre a palavra-chave do cenário (custo, latência, compliance, privacidade, atualização de dados).
3. Elimine distratores que resolvem problema errado.
4. Marque todas as respostas certas em múltiplas respostas (sem crédito parcial).
5. Desconfie de NEVER / ALWAYS / ONLY.
6. Responda TODAS as questões — sem resposta = erro.
7. Revise as não respondidas no tempo restante (90 min / 65 questões ≈ 83 s por questão).

---

## 11. Recursos Oficiais de Estudo

| Recurso | Link |
|---|---|
| **Página do exame AIF-C01** | https://aws.amazon.com/certification/certified-ai-practitioner/ |
| **Exam Guide (HTML oficial)** | https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/ai-practitioner-01.html |
| **Exam Guide (PDF)** | https://d1.awsstatic.com/training-and-certification/docs-ai-practitioner/AWS-Certified-AI-Practitioner_Exam-Guide.pdf |
| **Skill Builder — Exam Prep Plan AIF-C01** | https://skillbuilder.aws/category/exam-prep/ai-practitioner-AIF-C01 |
| **Exam Prep Plan em PT-BR (Skill Builder)** | https://skillbuilder.aws/learning-plan/3NRN71QZR2/ |
| **Official Practice Question Set (BenchPrep)** | https://awscertificationpractice.benchprep.com/app/aws-certified-ai-practitioner-official-practice-question-set-aif-c01-v2 |
| **Documentação Amazon Bedrock** | https://docs.aws.amazon.com/bedrock |
| **Documentação Amazon SageMaker** | https://docs.aws.amazon.com/sagemaker |
| **Responsible AI (AWS)** | https://aws.amazon.com/machine-learning/responsible-ai/ |
| **Simulado deste repo** | `index.html` (30 questões) |
| **Slides de revisão** | `estudo.html` |
| **Cola sheet** | `quickref.md` |
| **Laboratórios** | `labs/` |
| **Simulados externos** | Tutorials Dojo · Whizlabs · BenchPrep (links no `plano-de-estudos.md`) |

---

> **Bons estudos!** A AIF-C01 é a certificação Foundational de IA da AWS. Priorize o **Domínio 3 (28%)**: domine Bedrock, RAG, prompt engineering e fine-tuning — juntos com o Domínio 2, a GenAI representa **52% da prova**. Depois venha Domínio 1 (20%) e feche com Responsável IA e Segurança (28% somados) — blocos de pontos fáceis.




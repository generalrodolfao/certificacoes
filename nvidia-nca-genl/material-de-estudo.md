# Guia de Estudo — NVIDIA-Certified Associate: Generative AI with LLMs (NCA-GENL)

> **Certificação:** NVIDIA-Certified Associate: Generative AI with LLMs (NCA-GENL)
> **Nível:** Associate (entry-level) — valida fundamentos para desenvolver, integrar e manter aplicações de GenAI/LLMs com soluções NVIDIA
> **Duração da prova:** 60 minutos (1 hora)
> **Número de questões:** 50–60 de múltipla escolha (simples e múltipla seleção)
> **Preço:** US$ 125 (vouchers de 50% off em webinars oficiais podem reduzir para ~US$ 62,50)
> **Formato:** online, remotamente proctorada via **Certiverse** (certiverse.com/#/checkout/nvidia/store-exam/NCA-GENL)
> **Resultado:** pass/fail — a NVIDIA **não publica nota de corte**; a comunidade converge para **~70%**
> **Validade:** 2 anos (renovação refazendo a prova na versão vigente)
> **Idioma:** Inglês (também disponível em chinês simplificado)
> **Pré-requisito:** nenhum formal — recomendado conhecimento básico de GenAI/LLMs + Python

---

## Índice

1. [Visão Geral e Domínios da Prova](#1-visão-geral-e-domínios-da-prova)
2. [Core ML e Conhecimento de IA (30%)](#2-core-ml-e-conhecimento-de-ia-30)
3. [Desenvolvimento de Software (24%)](#3-desenvolvimento-de-software-24)
4. [Experimentação (22%)](#4-experimentação-22)
5. [Análise e Visualização de Dados (14%)](#5-análise-e-visualização-de-dados-14)
6. [IA Confiável (Trustworthy AI — 10%)](#6-ia-confiável-trustworthy-ai--10)
7. [Tabela de Conceitos-Chave](#7-tabela-de-conceitos-chave)
8. [Stack NVIDIA — O que cada peça faz](#8-stack-nvidia--o-que-cada-peça-faz)
9. [Cenários Práticos de Prova](#9-cenários-práticos-de-prova)
10. [Erros Comuns](#10-erros-comuns)
11. [Dicas de Prova](#11-dicas-de-prova)
12. [Recursos Oficiais de Estudo](#12-recursos-oficiais-de-estudo)

---

## 1. Visão Geral e Domínios da Prova

A NCA-GENL é a porta de entrada técnica para LLM/GenAI da NVIDIA. Ela testa **compreensão de conceito e cenário**, não decoreba de comandos ou flags. ~40% das questões envolvem a stack NVIDIA (TensorRT, Triton, NeMo, NIM, cuDF, DGX/AI Enterprise), então é obrigatório saber *o que cada peça faz* e *quando usar qual*.

| Domínio (Blueprint oficial) | Peso | Questões estimadas (50–60) |
|---|---|---|
| **1. Core Machine Learning and AI Knowledge** | **30%** | 15–18 |
| **2. Software Development** | **24%** | 12–14 |
| **3. Experimentation** | **22%** | 11–13 |
| **4. Data Analysis and Visualization** | **14%** | 7–8 |
| **5. Trustworthy AI** | **10%** | 5–6 |

> ⚠️ **Regra de ouro para cenários:** identifique o **problema** no enunciado (latência, custo de memória, dados proprietários, alucinação, privacidade, treino de modelo) e escolha a **peça certa da stack** ou a **técnica certa** — sem querer resolver o que não foi pedido. Ex.: RAG resolve *conhecimento desatualizado/dados proprietários*; fine-tuning resolve *comportamento/estilo/tarefa específica*; TensorRT resolve *latência*; NIM resolve *deploy*; NeMo resolve *treino/fine-tuning*.

**Tipos de questão:** múltipla escolha (1 resposta), múltipla seleção (marque 2 ou 3) e cenários com contexto. Inglês é o idioma do exame — sem PT-BR disponível.

**Fatos que podem cair em "quantas questões/tempo":** 50–60 questões · 60 min · pass/fail (~70%) · US$ 125 · 2 anos de validade · Certiverse · 5 tentativas máx./12 meses · 14 dias de espera entre tentativas.

---

## 2. Core ML e Conhecimento de IA (30%)

O maior domínio. Vai de fundamentos de ML/redes neurais até a arquitetura transformer, que sustenta todos os LLMs modernos.

### 2.1 Fundamentos de Machine Learning

| Conceito | Definição | Detalhe que cai na prova |
|---|---|---|
| **Supervisionado vs Não supervisionado** | Supervisionado usa rótulos (ex.: classificação, regressão); não supervisionado encontra estrutura sem rótulos (ex.: clustering) | "Treino com pares (x, y)" → supervisionado |
| **Self-supervised (auto-supervisionado)** | O modelo cria os rótulos a partir dos próprios dados (ex.: next-token prediction) | É como transformers/BERT/GPT pré-treinaram |
| **Treino vs Inferência** | Treino = ajustar pesos; inferência = usar o modelo para prever | Inferência é a fase de uso/run-time |
| **Loss function** | Mede o erro entre previsão e alvo | Cross-entropy é comum em LLMs |
| **Gradiente descent / backpropagation** | Mecanismo de atualização dos pesos | Motor do aprendizado de redes neurais |
| **Overfitting vs Underfitting** | Overfitting = decorou os dados de treino (baixa generalização); underfitting = modelo simples demais | Overfitting: alto erro no val, baixo no treino |
| **Cross-validation** | Divide os dados para validar generalização | Train/val/test split |
| **Transfer learning** | Aproveitar pesos pré-treinados para uma tarefa nova | Base de todo fine-tuning |

### 2.2 Arquitetura Transformer ("Attention Is All You Need", 2017)

**Por que o transformer?** Ele substituiu RNN/LSTM ao processar a sequência em **paralelo** usando **self-attention** — o que escala muito bem em GPU. É a base de todos os LLMs modernos.

```
Entrada (tokens) → Embeddings + Posicional → Self-Attention (multi-head) → Feed-Forward → ... → Saída
```

| Componente | Função |
|---|---|
| **Tokenização** | Quebra o texto em unidades (tokens/subwords — BPE, WordPiece, SentencePiece) |
| **Embeddings** | Converte tokens em vetores densos; similares ficam próximos no espaço vetorial |
| **Positional encoding** | Injeta a posição dos tokens (attention não tem noção de ordem por si só) |
| **Self-Attention** | Cada token pesa a relevância de todos os outros tokens do contexto |
| **Multi-head attention** | Várias "cabeças" de atenção em paralelo capturam relações diferentes (Q/K/V = Query/Key/Value) |
| **Feed-Forward (MLP)** | Transformação não linear após a atenção |
| **Layer Normalization / Resíduos** | Estabilizam o treino de redes profundas |
| **Softmax** | Converte os scores de atenção em probabilidades |

**Q, K, V (Query, Key, Value):** a atenção calcula uma pontuação de similaridade entre a **Query** de um token e as **Keys** dos demais (produto escalar), normaliza com softmax, e usa os pesos para combinar os **Values**. Matematicamente: `Attention(Q, K, V) = softmax(Q·Kᵀ/√dₖ)·V`.

**Três famílias de arquitetura (memorize — cai muito):**

| Arquitetura | Orientação | Modelos | Uso típico |
|---|---|---|---|
| **Encoder-only** | Entende o texto (bidirecional) | **BERT** | Classificação, NER, sentiment analysis, embeddings |
| **Decoder-only** | Gera texto (autoregressivo, unidirecional) | **GPT** | Geração, chat, completion — maioria dos LLMs |
| **Encoder-decoder** | Entende e gera | **T5** | Tradução, summarization, QA |

- **Autoregressivo:** o modelo prevê o próximo token um a um, alimentando a saída de volta como entrada (geração token a token).
- **Context window:** número máximo de tokens (prompt + saída) que o modelo consegue atender de uma vez.
- **Escalas:** *scaling laws* — mais parâmetros, dados e compute → melhor desempenho previsível.

### 2.3 Embeddings e Busca Semântica

| Conceito | Detalhe |
|---|---|
| **Embedding** | Vetor denso de números que representa o significado de texto/token |
| **Word2Vec** | Modelo clássico de embeddings por palavra (contexto → vetor) |
| **Sentence/contextual embeddings** | Vetores para frases/documentos; consideram o contexto (ex.: BERT embeddings, modelos de retriever) |
| **Similaridade cosseno** | Métrica padrão para comparar embeddings (ângulo entre vetores) |
| **Vector database (FAISS, Milvus, Chroma)** | Indexa e busca embeddings de forma eficiente — base do RAG |
| **NeMo Retriever** | Kit NVIDIA para recuperação (embeddings + retrieval) |

**Por que embeddings importam para a prova:** são a ponte entre texto e matemática — e o coração do **RAG** (recuperar documentos por similaridade semântica, não por palavra-chave exata).

### 2.4 Ciclo de vida de um LLM (memorize a ordem)

```
Pré-treino (pré-treinamento) → Instruction tuning (ajuste por instruções) → Alignment (RLHF) → Fine-tuning (opcional) → Deploy/Inferência
```

| Etapa | O que é | Exemplo de ferramenta |
|---|---|---|
| **Pré-treino** | Modelo aprende a prever o próximo token em terabytes de texto (self-supervised) | NeMo, Megatron |
| **Instruction tuning / SFT** | Ajuste supervisionado com exemplos (instrução → resposta) para seguir comandos | NeMo, Hugging Face |
| **Alignment (RLHF)** | Reinforcement Learning from Human Feedback — alinha a saída às preferências humanas (helpful, honest, harmless) | NeMo |
| **Fine-tuning (PEFT/LoRA)** | Especializa o modelo para uma tarefa/domínio com menos custo | PEFT, LoRA |
| **Inferência** | Uso do modelo em produção | NIM, Triton, TensorRT-LLM |

**Parâmetros de decodificação (cai na prova):**

| Parâmetro | Efeito |
|---|---|
| **Temperature** | Maior = mais criativo/aleatório; menor = mais determinístico/focado |
| **Top-p (nucleus sampling)** | Amostra do menor conjunto de tokens cujas probabilidades somam p |
| **Top-k** | Restringe a amostragem aos k tokens mais prováveis |
| **Max tokens** | Limita o tamanho da resposta |
| **Greedy decoding** | Sempre escolhe o token mais provável (determinístico, pode repetir) |

---

## 3. Desenvolvimento de Software (24%)

Testa a camada de **código e integração**: bibliotecas Python, Hugging Face, LangChain/LangGraph, deploy com a stack NVIDIA.

### 3.1 Python e bibliotecas para LLM

| Biblioteca | Papel |
|---|---|
| **NumPy** | Arrays numéricos, álgebra linear |
| **spaCy** | NLP tradicional: tokenização, NER, POS tagging |
| **Hugging Face `transformers`** | Carregar, usar e fine-tunar modelos pré-treinados (padrão de facto) |
| **Hugging Face `datasets` / `tokenizers`** | Datasets de NLP e tokenização rápida |
| **LangChain** | Orquestração de pipelines LLM: chains, prompt templates, integração com vector stores e ferramentas |
| **LangGraph** | Grafo de estado para construir **agentes** e fluxos com loops/condições (evolução do LangChain para agentes) |
| **FAISS / Chroma / Milvus** | Vector databases para RAG |
| **PEFT** | Parameter-Efficient Fine-Tuning (LoRA, etc.) |
| **Keras** | Framework de DL tradicional |

### 3.2 Hugging Face `transformers` — o essencial

```python
from transformers import pipeline, AutoTokenizer, AutoModelForCausalLM

# Pipeline encapsula tokenização + modelo + decoding
gen = pipeline("text-generation", model="gpt2")
saida = gen("A IA generativa", max_new_tokens=20)

# Fluxo manual equivalente:
tokenizer = AutoTokenizer.from_pretrained("gpt2")
model = AutoModelForCausalLM.from_pretrained("gpt2")
ids = tokenizer.encode("A IA generativa", return_tensors="pt")
out = model.generate(ids, max_new_tokens=20)
print(tokenizer.decode(out[0]))
```

- `AutoTokenizer` + `AutoModel...` + `pipeline` cobrem ~80% dos cenários.
- `model.generate()` controla a decodificação (temperature, top-p, max_new_tokens).

### 3.3 LangChain / LangGraph — orquestração

| Componente | Função |
|---|---|
| **PromptTemplate** | Templates de prompt com placeholders (base do prompt engineering em código) |
| **Chain** | Sequência de chamadas (LLM + ferramentas + formatação) |
| **Retriever** | Busca em vector store (peça central do RAG em código) |
| **Agent** | LLM decide quais ferramentas chamar (ex.: pesquisar, calcular) |
| **LangGraph** | Grafos de estado: agentes com loops, memória e fluxos condicionais |

### 3.4 LLM integration e deployment — quando usar cada peça da stack

| Problema | Peça da stack |
|---|---|
| Rodar inferência de LLM com baixa latência/alta throughput em GPU | **TensorRT-LLM** (otimiza kernels, quantização, KV cache) |
| Servir modelos de qualquer framework em escala (batching dinâmico) | **Triton Inference Server** |
| Deploy de microserviço de inferência pronto (OpenAI-compatible API) | **NIM** (NVIDIA Inference Microservices) |
| Treinar/fine-tunar LLMs (distribuído, LoRA, RLHF) | **NeMo** |
| Catálogo de modelos pré-treinados, containers e SDKs | **NGC** (catalog.ngc.nvidia.com) |
| Acelerar dataframes/processamento de dados em GPU | **cuDF / RAPIDS** |
| Recuperação de contexto para RAG | **NeMo Retriever** |
| Guarda-corpos de segurança para os LLM | **NeMo Guardrails** |

> 💡 **Dica de prova:** a resposta "NVIDIA" vence quando a questão fala de otimização de inferência (TensorRT-LLM), deploy (NIM/Triton) ou treino/fine-tuning (NeMo). Não troque por soluções genéricas.

---

## 4. Experimentação (22%)

Testa **design de experimentos, avaliação de modelos, hyperparâmetros e fine-tuning**.

### 4.1 Fine-tuning vs RAG vs Prompt (decisão que cai MUITO)

| Abordagem | O que faz | Quando usar | Custo |
|---|---|---|---|
| **Prompt engineering** | Instrui o modelo sem mudar pesos | Tarefa simples, rápido, pouca especialização | Nenhum (compute apenas) |
| **RAG** | Injeta conhecimento recuperado no contexto em tempo de inferência | **Dados proprietários, conhecimento que muda/com frequência atualiza**, reduzir alucinação | Vector store + retrieval |
| **Fine-tuning completo** | Re-treina todos os pesos com dados específicos | Mudança de comportamento/estilo/tonalidade, domínio muito específico | Alto (GPU, tempo, dados) |
| **PEFT / LoRA / QLoRA** | Treina um pequeno conjunto de parâmetros/adaptadores | Especialização com pouco compute e memória | Baixo |

> ⚠️ **Armadilha clássica:** RAG **não altera os pesos** do modelo — adiciona conhecimento em tempo de inferência. Fine-tuning muda o comportamento aprendido. "Dados proprietários que mudam todo mês" → **RAG** (e não fine-tuning).

### 4.2 PEFT, LoRA e QLoRA

| Técnica | O que é |
|---|---|
| **Full fine-tuning** | Atualiza todos os parâmetros (caro) |
| **PEFT** (Parameter-Efficient Fine-Tuning) | Família de técnicas que treinam poucos parâmetros |
| **LoRA** (Low-Rank Adaptation) | Congela os pesos originais e adiciona pequenas matrizes de baixo posto treináveis |
| **QLoRA** | LoRA + quantização do modelo base (4-bit) — fine-tune de LLMs grandes em 1 GPU |

**Por que LoRA?** Reduz memória e custo; adaptadores são pequenos e portáteis; mantém o modelo base intacto (pode trocar de adaptador por tarefa).

### 4.3 Métricas de avaliação de LLM (memorize o que cada uma mede)

| Métrica | O que mede | Direção boa |
|---|---|---|
| **Perplexity** | Quão bem o modelo prevê o texto (probabilidade) | **Menor é melhor** |
| **BLEU** | Precisão de n-gramas (original: tradução automática) | Maior é melhor |
| **ROUGE** | Sobreposição de n-gramas entre resumo gerado e referência (foco em recall) | Maior é melhor |
| **BERTScore** | Similaridade semântica por embeddings entre gerado e referência | Maior é melhor |
| **Faithfulness / Groundedness** | A resposta está **fiel/ancorada** ao contexto fornecido (RAG) | Maior é melhor |
| **Relevance** | A resposta é relevante à pergunta | Maior é melhor |
| **Acurácia/F1** | Métricas tradicionais de classificação | Maior é melhor |

**Avaliação de RAG:** qualidade da recuperação (retrieval quality) + qualidade da resposta (faithfulness, groundedness). **LLM-as-a-judge** e avaliação humana são usados quando métricas automáticas não capturam qualidade de texto aberto.

### 4.4 Design de experimento e hyperparâmetros

- **Train/validation/test splits:** treino ajusta pesos; val ajusta hyperparâmetros; test mede generalização final.
- **Hyperparâmetros que mais caem:** learning rate, batch size, número de epochs, temperature/top-p (geração).
- **Overfitting:** mitigar com regularização, dropout, early stopping, data augmentation, mais dados.
- **Rastreamento de experimentos:** MLflow, Weights & Biases.
- **A/B testing / comparação de modelos:** use a **mesma divisão de dados** e métricas estatísticas consistentes (não compare modelos treinados em dados diferentes).
- **RLHF e humanos rotulando:** usar avaliação humana para preferência e alinhamento.

---

## 5. Análise e Visualização de Dados (14%)

Testa **preparação de dados, análise exploratória, feature engineering e visualização**, com ênfase em pipeline acelerado por GPU (RAPIDS/cuDF).

### 5.1 Preprocessamento de texto para LLM

| Etapa | Função |
|---|---|
| **Limpeza** | Remover ruído, duplicatas, formatação inconsistente |
| **Deduplicação** | Dados duplicados enviesam o treino |
| **Tokenização** | Texto → tokens (BPE, WordPiece, SentencePiece) |
| **Chunking** | Dividir documentos longos em trechos para caber no contexto / vector store (RAG) |
| **Embeddings** | Texto → vetores para busca semântica |

**Estratégias de chunking (RAG):** fixed-size (tamanho fixo de tokens com overlap) vs semantic chunking (quebra por unidades de significado). Chunk muito grande = ruído no contexto; muito pequeno = perde contexto.

### 5.2 RAPIDS / cuDF (GPU dataframes)

| Ferramenta | Análogo CPU | O que faz |
|---|---|---|
| **cuDF** | pandas | Dataframes em GPU |
| **Dask cuDF** | pandas distribuído | Datasets maiores que a memória, em múltiplas GPUs |
| **cuML** | scikit-learn | ML em GPU (supervisionado e não supervisionado) |
| **cuGraph** | NetworkX | Análise de grafos em GPU |
| **XGBoost (com Dask)** | — | Treino em múltiplas GPUs |

- Por que GPU para dados: transformações de tabelas e EDA em datasets grandes ficam **ordens de magnitude mais rápidos** (paralelismo massivo).
- **Apache Arrow:** formato de colunas em memória usado por cuDF.

### 5.3 Visualização e EDA

- **EDA (Análise Exploratória de Dados):** entender distribuição, valores ausentes, outliers, relações.
- **Visualização:** matplotlib, seaborn, Plotly — para comunicar resultados (gráficos, charts, dashboards).
- **Identificar tendências e fatores** que afetam resultados da pesquisa (objetivo do domínio: extrair insights, embasar decisões).

---

## 6. IA Confiável (Trustworthy AI — 10%)

Menor peso, mas fácil de pontuar. Testa **bias, privacidade, transparência, alucinação e uso responsável**.

| Tema | O que cai |
|---|---|
| **Bias (viés)** | Tipos: histórico, de representação, de medição. Detectar e mitigar (dados balanceados, métricas de fairness) |
| **Alucinação** | Resposta plausível mas falsa. Mitigar: **RAG/grounding**, prompt instruindo "não invente", guardrails |
| **Privacidade** | PII (dados pessoais), anonimização, differential privacy, LGPD/GDPR |
| **Transparência e verificação** | Documentar decisões; sistemas audáveis e verificáveis |
| **Model governance** | Model cards (documentação do modelo), versionamento, conformidade |
| **Guarda-corpos (Guardrails)** | **NeMo Guardrails**: regras programáveis de segurança/tópicos; filtros de conteúdo, toxicidade |
| **Uso responsável** | Equilíbrio entre inovação e riscos; energia/eficiência (modelos menores quando suficientes) |
| **Regulação** | Contexto: EU AI Act, NIST AI RMF |

**Ferramentas NVIDIA para trustworthiness:** NeMo Guardrails (segurança/tópicos), NeMo SteerLM (controlar atributos da saída), políticas de NVIDIA para IA responsável e mitigação de bias.

---

## 7. Tabela de Conceitos-Chave

| Conceito | Uma linha |
|---|---|
| **Transformer** | Arquitetura base dos LLMs: self-attention + paralelismo (2017) |
| **Self-Attention** | Cada token pesa a relevância dos demais via Q/K/V |
| **Embedding** | Vetor denso que representa significado; similares próximos |
| **Tokenização** | Texto → tokens (BPE, WordPiece, SentencePiece) |
| **Context window** | Limite de tokens que o modelo atende por vez |
| **Autoregressivo** | Preve o próximo token um a um (decoder-only/GPT) |
| **Zero-shot** | Executa a tarefa sem exemplos |
| **Few-shot** | Executa com alguns exemplos no prompt |
| **CoT (chain-of-thought)** | "Pense passo a passo" — melhora raciocínio multi-step |
| **RAG** | Recupera conhecimento externo e injeta no contexto; não altera pesos |
| **PEFT** | Fine-tuning eficiente de poucos parâmetros |
| **LoRA** | Adaptadores de baixo posto treináveis (congela o modelo base) |
| **QLoRA** | LoRA + quantização 4-bit (fine-tune em 1 GPU) |
| **RLHF** | Alinha saída a preferências humanas |
| **Perplexity** | Quão bem o modelo prevê o texto (menor melhor) |
| **Faithfulness/Groundedness** | A resposta está ancorada no contexto (RAG) |
| **NIM** | Microserviço de inferência pronto (API OpenAI-compatible) |
| **Triton** | Servidor de inferência de múltiplos frameworks com batching dinâmico |
| **TensorRT-LLM** | Otimização de inferência de LLM (quantização, kernels, KV cache) |
| **NeMo** | Framework NVIDIA de treino/fine-tuning/deploy de LLM |
| **cuDF** | pandas em GPU |
| **NeMo Retriever** | Recuperação/embeddings para RAG |
| **NeMo Guardrails** | Guarda-corpos de segurança para LLM |

---

## 8. Stack NVIDIA — O que cada peça faz

```
Aplicações/Agentes (LangChain, LangGraph, NIM APIs)
        │
        ▼
Inferência otimizada → TensorRT-LLM · Triton Inference Server · NIM
        │
        ▼
Modelo & Framework → NeMo (treino/fine-tune) · Hugging Face transformers · Nemotron
        │
        ▼
Dados acelerados → RAPIDS (cuDF, cuML, cuGraph) · NeMo Retriever (RAG)
        │
        ▼
Fundação → CUDA · Tensor Cores · GPUs (A100/H100/L40S...) · NGC (containers/modelos)
```

| Camada | Componentes | Papel na prova |
|---|---|---|
| **Fundação** | CUDA, Tensor Cores, GPUs, NGC | Entender que GPUs aceleram matmul/atenção em paralelo |
| **Dados** | RAPIDS (cuDF/cuML/cuGraph), NeMo Retriever | Preparar dados e vetorizar em GPU |
| **Modelo** | NeMo, Nemotron, Hugging Face | Treinar/fine-tunar/carregar LLM |
| **Inferência** | TensorRT-LLM, Triton, NIM | Servir com baixa latência e alto throughput |
| **App/Agentes** | LangChain, LangGraph, NIM APIs | Orquestrar aplicações e agentes |
| **Governança** | NeMo Guardrails, NGC, políticas | Segurança, bias, privacidade |

**Por que GPU acelera LLM:** LLMs são multiplicação de matrizes (matmul) e atenção em escala massiva — operações **paralelizáveis** por natureza. GPU tem milhares de cores/Tensor Cores executando em paralelo; CPU tem poucos cores poderosos em sequência. Por isso treino e inferência de LLM dependem de GPU.

---

## 9. Cenários Práticos de Prova

### 9.1 "Qual técnica usar?" — Guia rápido

| Palavra-chave no enunciado | Resposta esperada |
|---|---|
| Dados proprietários / conhecimento que muda com frequência | **RAG** |
| Modelo precisa mudar estilo/tom/comportamento | **Fine-tuning (PEFT/LoRA)** |
| Reduzir alucinação ancorando no documento | **RAG / grounding** + avaliação de faithfulness |
| Pouca memória GPU, fine-tune barato | **LoRA / QLoRA** |
| Baixa latência de inferência | **TensorRT-LLM** |
| Deploy rápido de microserviço de inferência | **NIM** |
| Servir múltiplos modelos/frameworks com batching | **Triton Inference Server** |
| Treinar/fine-tunar LLM em múltiplas GPUs | **NeMo** |
| Análise de tabelas grandes em GPU | **cuDF / RAPIDS** |
| Busca semântica sobre documentos | **Embeddings + Vector DB (FAISS)** |
| Controlar tópicos/segurança das respostas | **NeMo Guardrails** |
| Alinhar saída a preferências humanas | **RLHF** |
| Modelo entende texto (classificação/NER) | **Encoder-only (BERT)** |
| Modelo gera texto | **Decoder-only (GPT)** |
| Tradução/summarization | **Encoder-decoder (T5)** |
| Classificação sem exemplos | **Zero-shot** |
| Formato específico de saída com exemplos | **Few-shot** |
| Raciocínio multi-step/matemática | **Chain-of-thought (CoT)** |
| Resposta mais criativa | **Temperature maior** |
| Resposta determinística | **Temperature baixa / greedy** |

### 9.2 Cenário combinado (estilo prova)

**Cenário:** "Uma empresa quer que um LLM responda perguntas usando manuais internos que mudam mensalmente, sem re-treinar, e com respostas ancoradas nos documentos."
**Passos certos:** (1) indexar os manuais em chunks → embeddings → vector store; (2) RAG: recuperar trechos relevantes e injetar no prompt; (3) avaliar faithfulness/groundedness; (4) servir com NIM/Triton. NÃO é fine-tuning (não muda comportamento), NÃO é só prompt (o conhecimento não cabe no prompt).

---

## 10. Erros Comuns

1. **Confundir RAG com fine-tuning** — RAG não altera pesos; fine-tuning muda comportamento aprendido. "Dados que mudam" → RAG.
2. **Confundir os modelos** — encoder-only = entender (BERT); decoder-only = gerar (GPT); encoder-decoder = traduzir/resumir (T5).
3. **Inverter as métricas** — perplexity: **menor é melhor**; BLEU/ROUGE: maior é melhor.
4. **Achar que GPU é só "mais rápida por clock"** — GPU acelera por **paralelismo massivo** (milhares de cores), ideal para matmul/atenção.
5. **Escolher TensorRT quando o problema é deploy, ou NIM quando é latência** — TensorRT-LLM otimiza a inferência; NIM empacota/expõe o modelo; Triton serve; NeMo treina.
6. **Ignorar Trustworthy AI** — 10% da prova (~5–6 questões) pode decidir sua aprovação; estude bias, alucinação, privacidade e guardrails.
7. **Confundir NeMo Retriever com NeMo Guardrails** — Retriever = recuperação/RAG; Guardrails = segurança/tópicos.
8. **Achar que LoRA treina o modelo inteiro** — LoRA congela o modelo base e treina adaptadores de baixo posto.
9. **NÃO esquecer os fatos da prova** — US$ 125, 60 min, 50–60 questões, pass/fail ~70%, 2 anos, Certiverse, Inglês.
10. **Temperature:** alta = criativo/aleatório; baixa = determinístico. Não inverter.

---

## 11. Dicas de Prova

1. **Leia a última frase da questão primeiro** — o que está sendo perguntado (a peça certa, a técnica certa, o conceito).
2. Identifique o **problema** (latência, custo, conhecimento, alucinação, privacidade) e elimine opções que resolvem o problema errado.
3. **Quando a questão envolve a stack NVIDIA, a resposta NVIDIA (NIM/Triton/TensorRT/NeMo) costuma vencer** sobre alternativas genéricas.
4. Cuidado com **NEVER / ALWAYS / ONLY** — raramente são a resposta certa.
5. Em múltipla seleção, marque **somente** o que a pergunta pede.
6. **~1 min/questão** (60 min / 50–60 questões) — não trave em uma questão; marque e volte.
7. A prova é **pass/fail sem nota numérica**; mire **≥ 70% de forma consistente** nos simulados antes de agendar (a comunidade usa ~70% como barra; alguns alvos: 72–80% em simulados).
8. **Inglês:** revise termos técnicos em inglês (não há PT-BR). Se precisar, solicite acomodação de tempo.
9. **Agendar:** conta no Certiverse (certiverse.com), documento com foto, ambiente limpo/silencioso, webcam ligada. Máx. 5 tentativas/12 meses, 14 dias entre tentativas, reagendamento até 24 h antes.
10. **Depois de passar:** badge no Credly + certificado opcional. Vale 2 anos; renovar = refazer a prova.

---

## 12. Recursos Oficiais de Estudo

| Recurso | Link |
|---|---|
| **Página oficial da certificação NCA-GENL** | https://www.nvidia.com/en-us/learn/certification/generative-ai-llm-associate/ |
| **Estudo Guia (Study Guide — PDF oficial)** | https://nvdam.widen.net/s/rpdddpdgtc/nvt-certification-exam-study-guide-gen-ai-llm-3262644-r7-web |
| **Registro no Certiverse (agendamento)** | https://www.certiverse.com/#/checkout/nvidia/store-exam/NCA-GENL |
| **Catálogo de certificações NVIDIA** | https://www.nvidia.com/en-us/learn/certification/ |
| **NVIDIA DLI — cursos gratuitos** | https://learn.nvidia.com/ (filtro *Price → Free*) |
| **NVIDIA Training (cursos pagos)** | https://www.nvidia.com/en-us/training/ |

### Cursos DLI recomendados pelo blueprint oficial (NCA-GENL)

| Curso (self-paced) | Código | Duração | Custo | Cobre |
|---|---|---|---|---|
| Getting Started With Deep Learning | S-FX-01 | 8 h | US$ 90 | Core ML/AI, DL, transfer learning |
| Accelerating End-to-End Data Science Workflows | S-DS-01 | 8 h | US$ 90 | Data Analysis, cuDF/cuML/cuGraph, Triton |
| Introduction to Transformer-Based NLP | S-FX-08 | 6 h | US$ 30 | Transformers, self-attention, BERT/Megatron |
| Building LLM Applications with Prompt Engineering | S-FX-12 | 8 h | US$ 90 | Prompt engineering, LLM apps |
| Rapid Application Development With LLMs | S-FX-26 | 8 h | US$ 90 | Desenvolvimento e integração de LLM (LangChain/NIM) |

> Existem também versões **workshop** (C-FX-01, C-DS-02, C-FX-03, C-FX-11, C-FX-09, 8 h, US$ 500). **Dica de custo:** muitos cursos têm versão gratuita no DLI (filtro *Free*) — ex.: *Getting Started with Deep Learning*, *Generative AI Explained*, *Building RAG Agents with LLMs*, *Fundamentals of Accelerated Computing with CUDA Python*, *Accelerate Data Science Workflows with RAPIDS*.

### Materiais complementares oficiais (citados na página do exame)

| Material | Tipo |
|---|---|
| Getting Started With Large Language Models for Enterprise Solutions | Blog (20 min) |
| The Fast Path to Developing With LLMs | Vídeo on-demand (50 min) |
| Running Your Own LLM | Vídeo on-demand (40 min) |
| What Is Retrieval-Augmented Generation (RAG)? | Blog (15 min) |
| Trustworthy AI | Página NVIDIA |

### Docs e blogs de apoio

| Recurso | Link |
|---|---|
| **docs.nvidia.com** | https://docs.nvidia.com/ (TensorRT-LLM, Triton, NeMo, NIM, CUDA) |
| **NVIDIA Developer Blog** | https://developer.nvidia.com/blog |
| **Hugging Face Docs** | https://huggingface.co/docs |
| **LangChain Docs** | https://python.langchain.com |
| **NGC Catalog** | https://catalog.ngc.nvidia.com |
| **Simulado deste repo** | `index.html` (30 questões) |
| **Apresentação** | `estudo.html` (slides de revisão) |
| **Minhas anotações de prova** | https://github.com/rodolfoov/certificacoes |

---

> **Bons estudos!** A NCA-GENL concentra 76% do peso em três domínios — Core ML/AI (30%), Software Development (24%) e Experimentation (22%). Domine transformadores/attention, embeddings, prompt engineering, RAG × fine-tuning e o papel de cada peça da stack NVIDIA (TensorRT, Triton, NIM, NeMo, cuDF) — isso sozinho cobre a maior parte da prova.

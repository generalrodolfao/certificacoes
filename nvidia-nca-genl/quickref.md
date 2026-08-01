# NCA-GENL Quick Reference — Cola Sheet

**NVIDIA-Certified Associate: Generative AI with LLMs (NCA-GENL)** — Associate, entry-level
Aprovação: **pass/fail (~70%)** | Duração: **60 min** | **50–60 questões** de múltipla escolha/seleção
Preço: **US$ 125** (vouchers 50% off em webinars → ~US$ 62,50) | **Validade: 2 anos**
Formato: **online, proctorada via Certiverse** | Idioma: **Inglês** (também chinês simplificado)
Limites: máx. 5 tentativas/12 meses · 14 dias entre tentativas · reagendamento até 24 h antes

---

## 1. Domínios e Pesos (cai na prova)

| Domínio | Peso | Questões (50–60) |
|---|---|---|
| **1. Core Machine Learning and AI Knowledge** | 30% | 15–18 |
| **2. Software Development** | 24% | 12–14 |
| **3. Experimentation** | 22% | 11–13 |
| **4. Data Analysis and Visualization** | 14% | 7–8 |
| **5. Trustworthy AI** | 10% | 5–6 |

Core ML + Software Dev + Experimentation = **76% da prova**. ~40% das questões envolvem a **stack NVIDIA**.

> ⚠️ Regra de ouro: identifique o **problema** (latência, custo, dados proprietários, alucinação, privacidade) e escolha a **peça/ técnica certa** — sem resolver o que não foi pedido.

---

## 2. Arquitetura Transformer ("Attention Is All You Need", 2017)

- Base de todos os LLMs. Substituiu RNN/LSTM: processa sequência em **paralelo** com **self-attention** (escala em GPU).
- **Self-Attention:** cada token pesa a relevância de todos os outros.
- **Q/K/V:** `Attention(Q,K,V) = softmax(Q·Kᵀ/√dₖ)·V`
- **Multi-head attention:** várias cabeças em paralelo → relações diferentes.
- **Positional encoding:** injeta ordem (attention não tem noção de posição).
- Fluxo: **Tokens → Embeddings + Posicional → Multi-head Attention → Feed-Forward → Saída**.

**Três famílias (memorize):**

| Arquitetura | Orientação | Modelos | Uso |
|---|---|---|---|
| **Encoder-only** | Entende (bidirecional) | BERT | Classificação, NER, sentiment, embeddings |
| **Decoder-only** | Gera (autoregressivo) | GPT | Geração, chat, completion |
| **Encoder-decoder** | Entende + gera | T5 | Tradução, summarization |

- **Autoregressivo:** prevê o próximo token um a um (saída vira entrada).
- **Context window:** limite de tokens (prompt + saída) atendidos de uma vez.

---

## 3. Tokenização, Embeddings e Decodificação

- **Tokenização:** texto → tokens. BPE, WordPiece, SentencePiece.
- **Embedding:** vetor denso de significado; similares próximos. Similaridade = **cosseno**.
- **Word2Vec:** embeddings por palavra (contexto → vetor).
- **Vector DB:** FAISS, Milvus, Chroma — busca semântica (base do RAG).

| Parâmetro | Efeito |
|---|---|
| **Temperature** | ↑ = criativo/aleatório · ↓ = determinístico |
| **Top-p (nucleus)** | Amostra do menor conjunto de tokens cujas probs somam p |
| **Top-k** | Restringe aos k tokens mais prováveis |
| **Max tokens** | Limita tamanho da resposta |
| **Greedy** | Sempre o token mais provável (determinístico, pode repetir) |

---

## 4. Prompt Engineering

| Técnica | O que é |
|---|---|
| **Zero-shot** | Executa a tarefa sem exemplos |
| **Few-shot** | Alguns exemplos no prompt (formato/comportamento) |
| **CoT (chain-of-thought)** | "Pense passo a passo" — melhora raciocínio multi-step/matemática |
| **System prompt** | Persona/regras que valem para a conversa toda |
| **Output estruturado / function calling** | Formato fixo de saída para código |

---

## 5. RAG vs Fine-tuning vs Prompt (decisão que cai MUITO)

| Abordagem | Muda pesos? | Quando usar |
|---|---|---|
| **Prompt** | ❌ | Tarefa simples, rápido |
| **RAG** | ❌ (injeta contexto na inferência) | **Dados proprietários/que mudam**, reduzir alucinação |
| **Fine-tuning completo** | ✅ todos | Mudar comportamento/estilo/domínio |
| **PEFT / LoRA / QLoRA** | ✅ poucos | Especialização barata em memória/GPU |

> ⚠️ RAG **não altera os pesos**. "Manuais que mudam mensalmente" → **RAG**, não fine-tuning.

**PEFT:** treina poucos parâmetros. **LoRA:** congela o modelo base + adaptadores de **baixo posto** treináveis. **QLoRA:** LoRA + quantização 4-bit → fine-tune de LLM grande em 1 GPU.

**Ciclo de vida LLM:** Pré-treino (self-supervised) → Instruction tuning/SFT → Alignment (RLHF) → Fine-tuning → Inferência.
**RLHF:** Reinforcement Learning from Human Feedback → alinha à preferência humana (helpful, honest, harmless).

---

## 6. Métricas de Avaliação (memorize a direção)

| Métrica | Mede | Bom |
|---|---|---|
| **Perplexity** | Previsão do texto (probabilidade) | **menor** |
| **BLEU** | Precisão de n-gramas (tradução) | maior |
| **ROUGE** | Sobreposição de n-gramas (summarization, recall) | maior |
| **BERTScore** | Similaridade semântica (embeddings) | maior |
| **Faithfulness / Groundedness** | Resposta ancorada ao contexto (RAG) | maior |
| **Relevance** | Resposta relevante à pergunta | maior |

**Eval de RAG = retrieval quality + faithfulness/groundedness.** LLM-as-judge e avaliação humana para texto aberto.
Overfitting: alto erro no val, baixo no treino → mitigar: regularização, dropout, early stopping, mais dados.

---

## 7. Stack NVIDIA — Peça certa para o problema

| Problema | Peça |
|---|---|
| **Baixa latência / alta throughput** de inferência LLM | **TensorRT-LLM** (quantização, kernels fusionados, KV cache) |
| Servir vários modelos/frameworks, batching dinâmico | **Triton Inference Server** |
| Deploy rápido de microserviço (API OpenAI-compatible) | **NIM** |
| Treinar / fine-tunar LLM (distribuído, LoRA, RLHF) | **NeMo** |
| Catálogo de modelos/containers pré-treinados | **NGC** |
| Dataframes/processamento de dados em GPU | **cuDF / RAPIDS** (cuML, cuGraph) |
| Recuperação para RAG | **NeMo Retriever** |
| Segurança / tópicos das respostas | **NeMo Guardrails** |

**Fundação:** CUDA + Tensor Cores + GPUs (A100/H100). GPU acelera LLM por **paralelismo massivo** em matmul/atenção.

**Data analysis acelerada:** cuDF = pandas em GPU · Dask cuDF = datasets > memória · cuML = scikit-learn em GPU · cuGraph = grafos (NetworkX). **Arrow** = formato colunar em memória.

---

## 8. Hugging Face + LangChain (essencial em código)

```python
from transformers import pipeline, AutoTokenizer, AutoModelForCausalLM
gen = pipeline("text-generation", model="gpt2")
gen("A IA generativa", max_new_tokens=20)
# ou: tokenizer + AutoModelForCausalLM + model.generate(ids, temperature=0.7, top_p=0.9)
```

| Componente | Função |
|---|---|
| **AutoTokenizer / AutoModel** | Carregar tokenizer/modelo pré-treinado |
| **pipeline** | Encapsula tokenização + modelo + decoding |
| **LangChain PromptTemplate / Chain / Retriever / Agent** | Orquestração: templates, cadeias, RAG, agentes |
| **LangGraph** | Grafos de estado → **agentes** com loops/memória/condições |
| **PEFT** | Fine-tuning eficiente (LoRA) |

---

## 9. Trustworthy AI (10% — fácil de pontuar)

- **Bias:** histórico, representação, medição → detectar/mitigar (dados balanceados, fairness).
- **Alucinação:** resposta plausível e falsa → mitigar com **RAG/grounding**, prompt "não invente", guardrails.
- **Privacidade:** PII, anonimização, differential privacy, LGPD/GDPR.
- **Transparência/verificação:** sistemas auditáveis, model cards, governance.
- **Ferramentas:** **NeMo Guardrails** (tópicos/segurança) · políticas NVIDIA de IA responsável.
- **Regulação:** EU AI Act, NIST AI RMF.

---

## 10. Palavra-chave → Resposta (cola rápida)

| Cenário | Resposta |
|---|---|
| Dados proprietários que mudam | **RAG** |
| Mudar estilo/tom do modelo | **Fine-tuning / LoRA** |
| Fine-tune com pouca memória | **QLoRA / LoRA** |
| Reduzir alucinação com fonte | **RAG / groundedness** |
| Baixa latência de inferência | **TensorRT-LLM** |
| Deploy de microserviço de inferência | **NIM** |
| Servir múltiplos modelos/frameworks | **Triton** |
| Treinar/fine-tunar em GPU | **NeMo** |
| Tabelas grandes em GPU | **cuDF / RAPIDS** |
| Busca semântica | **Embeddings + Vector DB (FAISS)** |
| Controlar tópicos/segurança | **NeMo Guardrails** |
| Alinhar a preferências humanas | **RLHF** |
| Classificação/NER (entender) | **Encoder-only (BERT)** |
| Gerar texto | **Decoder-only (GPT)** |
| Tradução/resumo | **Encoder-decoder (T5)** |
| Raciocínio multi-step | **Chain-of-thought** |
| Resposta criativa | **Temperature alta** |
| Resposta determinística | **Temperature baixa / greedy** |

---

## 11. Erros Comuns (não caia nesses)

1. **RAG × fine-tuning** — RAG não muda pesos; "dados que mudam" → RAG.
2. **Encoder × Decoder** — BERT entende, GPT gera, T5 traduz/resume.
3. **Perplexity** — **menor é melhor** (BLEU/ROUGE: maior).
4. **GPU não é "CPU mais rápida"** — é **paralelismo massivo** para matmul/atenção.
5. **TensorRT × NIM × Triton × NeMo** — otimizar/servir/servir múltiplos/treinar.
6. **NeMo Retriever × Guardrails** — recuperar vs proteger.
7. **LoRA** — treina adaptadores, não o modelo inteiro.
8. **Ignorar Trustworthy AI** — 10% decide aprovação.
9. **Temperature invertida** — ↑ criativo, ↓ determinístico.
10. **Fatos da prova** — US$ 125 · 60 min · 50–60 questões · ~70% · 2 anos · Certiverse · Inglês.

**Estratégia:** leia a última frase → identifique o problema → elimine distratores → cuidado com NEVER/ALWAYS/ONLY → marque e siga (~1 min/questão).

---

## 12. Recursos Rápidos

| Recurso | Link |
|---|---|
| Página oficial NCA-GENL | https://www.nvidia.com/en-us/learn/certification/generative-ai-llm-associate/ |
| Study Guide (PDF) | https://nvdam.widen.net/s/rpdddpdgtc/nvt-certification-exam-study-guide-gen-ai-llm-3262644-r7-web |
| Registrar no Certiverse | https://www.certiverse.com/#/checkout/nvidia/store-exam/NCA-GENL |
| DLI (cursos gratuitos) | https://learn.nvidia.com/ (filtro *Price → Free*) |
| Docs NVIDIA | https://docs.nvidia.com/ |
| Simulado deste repo | `index.html` (30 questões) |
| Slides de revisão | `estudo.html` |

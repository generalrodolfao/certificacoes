# NVIDIA-Certified Associate: Generative AI with LLMs (NCA-GENL) — Laboratórios (Python)

Estes arquivos são exemplos de referência para os tópicos práticos da certificação **NVIDIA-Certified Associate: Generative AI with LLMs (NCA-GENL)**.

Os labs cobrem os conceitos mais cobrados da prova:

| Lab | Conceito da prova |
|---|---|
| `transformer-attention.py` | Self-attention (Q/K/V), embeddings e a arquitetura transformer (Core ML/AI 30%) |
| `prompt-engineering.py` | Prompt engineering: zero-shot, few-shot, chain-of-thought (Core ML/AI 30%) |
| `rag-pipeline.py` | Pipeline de RAG: chunking, embeddings, vector store, retrieval, geração (Software Dev 24%) |
| `llm-eval.py` | Métricas de avaliação de RAG: retrieval quality, faithfulness, groundedness (Experimentation 22%) |
| `gpu-vs-cpu.py` | Por que GPU acelera LLM: matmul e paralelismo massivo (Core ML/AI 30% / Stack NVIDIA) |

## Pré-requisitos

- Python 3.10+
- **NumPy** (usado apenas em `transformer-attention.py` e `gpu-vs-cpu.py`)

```bash
pip install numpy
```

## Como usar

```bash
python labs/transformer-attention.py
python labs/prompt-engineering.py
python labs/rag-pipeline.py
python labs/llm-eval.py
python labs/gpu-vs-cpu.py
```

## Observações importantes

> ⚠️ **Sem dependência de GPU:** os labs são **educacionais** — demonstram a *lógica e o fluxo* dos conceitos que caem na prova usando CPU/numpy e **placeholders** no lugar de chamadas reais a modelos. A prova NCA-GENL é **conceitual** (múltipla escolha, sem labs hands-on): o objetivo aqui é fixar *o que cada componente faz e em que ordem*.

> 💡 **Para hands-on real** (opcional), use os cursos NVIDIA DLI gratuitos em learn.nvidia.com — ex.: *Building RAG Agents with LLMs*, *Getting Started with Deep Learning*, *Accelerate Data Science Workflows with RAPIDS* — que fornecem GPU em nuvem sem custo.

> 💡 **Dica de prova:** a prova testa **compreensão e cenário** — entenda *por que* a atenção paraleliza em GPU, *quando* usar RAG vs fine-tuning e *qual peça da stack* resolve o problema (TensorRT para latência, NIM para deploy, NeMo para treino/fine-tuning, cuDF para dados).

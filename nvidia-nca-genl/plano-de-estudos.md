# NVIDIA-Certified Associate: Generative AI with LLMs (NCA-GENL)

**Status:** Certificação Associate (ativa) — porta de entrada técnica em LLM/GenAI da NVIDIA
**Nível:** Associate (entry-level; recomendado conhecimento básico de GenAI/LLMs + Python)
**Pré-requisitos:** Nenhum formal. Recomendado: cursos DLI gratuitos (Fase 1 da trilha NVIDIA)
**Tempo de prova:** 60 minutos
**Formato:** 50–60 questões de múltipla escolha/seleção · online proctorada via **Certiverse** · pass/fail (~70%)
**Idioma:** Inglês (também chinês simplificado) — sem PT-BR
**Preço:** US$ 125 (vouchers de 50% off em webinars oficiais → ~US$ 62,50) · **Validade: 2 anos**

---

## 1. Metas

1. Dominar os 5 domínios com foco em **Core ML/AI (30%)**, **Software Development (24%)** e **Experimentation (22%)** — juntos somam **76% da prova**
2. Acumular **30–50 horas de estudo** em 4–6 semanas (~8h/semana)
3. Concluir **2+ simulados completos** (30 questões, ~30–40 min) com **≥ 70% consistente** (ideal: 72–80%) antes de agendar
4. Fixar as 4 áreas que mais caem: **arquitetura transformer/attention, embeddings, RAG × fine-tuning/PEFT/LoRA, e a stack NVIDIA (TensorRT, Triton, NIM, NeMo, cuDF)**
5. Aprender o **papel de cada peça da stack NVIDIA** — cenários de "qual ferramenta resolve o problema" são o coração da prova

> **Dados oficiais da prova:** US$ 125 · 60 min · 50–60 questões · pass/fail (NVIDIA não publica nota; comunidade ~70%) · válida 2 anos · Certiverse · 5 tentativas máx./12 meses, 14 dias entre tentativas.

---

## 2. Cronograma (4–6 semanas · ~8h/semana · 30–50h total)

| Semana | Foco | Recursos | Entregável |
|--------|------|----------|------------|
| **1** | Fundamentos Core ML/AI (30%): ML basics, transformers, self-attention, Q/K/V, tokenização, embeddings | `material-de-estudo.md` (seções 1–2) + DLI *Getting Started with Deep Learning* (grátis) + *Introduction to Transformer-Based NLP* (S-FX-08) | Resumo de 1 página: fluxo do transformer (tokens → attention → saída) + tabela encoder/decoder/encoder-decoder |
| **2** | LLMs na prática: prompt engineering (zero/few-shot/CoT), decodificação (temperature/top-p), Hugging Face `transformers` | `material-de-estudo.md` (seções 2.4, 3.1–3.2) + DLI *Building LLM Applications with Prompt Engineering* (S-FX-12) + `labs/prompt-engineering.py` e `labs/transformer-attention.py` | Rodar os 2 labs + flashcards de prompt techniques e parâmetros de decodificação |
| **3** | RAG + Software Development (24%): LangChain/LangGraph, vector DBs, deploy (NIM, Triton, TensorRT-LLM), stack NVIDIA | `material-de-estudo.md` (seções 3, 8) + DLI *Building RAG Agents with LLMs* (grátis) + *Rapid Application Development With LLMs* (S-FX-26) + `labs/rag-pipeline.py` e `labs/gpu-vs-cpu.py` | Diagrama do pipeline de RAG + tabela "problema → peça da stack" (TensorRT/Triton/NIM/NeMo/cuDF) |
| **4** | Experimentação (22%): fine-tuning vs RAG vs prompt, PEFT/LoRA/QLoRA, métricas (perplexity, BLEU, ROUGE, faithfulness), RLHF | `material-de-estudo.md` (seção 4) + `labs/llm-eval.py` + flashcards de métricas | Tabela RAG × fine-tuning × prompt + acrônimos de métricas decorados |
| **5** | Data Analysis (14%) + Trustworthy AI (10%): cuDF/RAPIDS, tokenização/chunking, bias, alucinação, privacidade, guardrails | `material-de-estudo.md` (seções 5–6) + DLI *Accelerate Data Science Workflows with RAPIDS* (grátis) + *Generative AI Explained* (grátis) | Mapa mental de Trustworthy AI + lista de medidas de mitigação de alucinação/bias |
| **6** | Revisão + simulados + agendamento | `quickref.md` + `index.html` (30 questões) + `estudo.html` (slides) + study guide oficial | **2+ simulados completos** com ≥ 70% consistente + plano de revisão dos erros + prova agendada no Certiverse |

**Distribuição semanal sugerida:** ~5h teoria + ~2h prática (labs/scripts) + ~1h flashcards/revisão. Reserve a Semana 6 para **simulados cronometrados** — simule 60 min sem pausa (tempo real de prova).

---

## 3. Cursos DLI recomendados

### 3.1 Gratuitos (learn.nvidia.com → filtro *Price → Free*)

| Curso | Por que fazer |
|-------|---------------|
| [Getting Started with Deep Learning](https://learn.nvidia.com/courses/course-detail?course_id=course-v1:DLI+S-FX-01+V1) | CNN/RNN/Transformer com GPU em nuvem — base do domínio Core ML (30%) |
| [Generative AI Explained](https://learn.nvidia.com/) | LLMs + modelos de difusão sem código — internaliza conceitos |
| [Building RAG Agents with LLMs](https://learn.nvidia.com/) | O mais valioso da trilha: RAG end-to-end (NeMo + LangChain + FAISS) |
| [Fundamentals of Accelerated Computing with CUDA Python](https://learn.nvidia.com/) | Entrada gratuita em CUDA — entenda por que GPU acelera matmul |
| [Accelerate Data Science Workflows with RAPIDS](https://learn.nvidia.com/) | pandas/cuDF em GPU — cobre o domínio Data Analysis (14%) |

### 3.2 Pagos recomendados pelo blueprint oficial (self-paced)

| Curso | Código | Custo |
|-------|--------|-------|
| Getting Started With Deep Learning | S-FX-01 | US$ 90 |
| Accelerating End-to-End Data Science Workflows | S-DS-01 | US$ 90 |
| Introduction to Transformer-Based NLP | S-FX-08 | US$ 30 |
| Building LLM Applications with Prompt Engineering | S-FX-12 | US$ 90 |
| Rapid Application Development With LLMs | S-FX-26 | US$ 90 |

> 💡 **Estratégia de conteúdo:** use os **DLI gratuitos** como base + `material-de-estudo.md` como referência principal. Se for comprar um pago, priorize **S-FX-26 (Rapid App Dev With LLMs)** — o mais alinhado ao exame. Não assista 5 cursos paralelos — isso dispersa.

---

## 4. Simulados (avaliar antes de agendar)

| Fonte | Link | Observação |
|-------|------|------------|
| **Simulado deste repo** | `index.html` (30 questões) | Diagnóstico inicial na Semana 2 e treino cronometrado na Semana 6 |
| **Study Guide oficial (PDF)** | https://nvdam.widen.net/s/rpdddpdgtc/nvt-certification-exam-study-guide-gen-ai-llm-3262644-r7-web | Questões de exemplo da própria NVIDIA |
| **Preporato NCA-GENL** | https://preporato.com/ | Simulados pagos com explicações e analytics por domínio |
| **CertificationPractice** | https://www.certificationpractice.com/ | Questões de prática por domínio |
| **Whizlabs / examcert.app** | https://www.whizlabs.com/ | Simulados adicionais (use com cautela — blueprint muda) |

**Critério de aprovação nos simulados:** **≥ 70% consistente em 2 simulados seguidos** (ideal: 72–80%) antes de agendar a prova real. Errou? Revise o tópico no `material-de-estudo.md` no mesmo dia — entenda o **porquê** de cada resposta, não decore.

---

## 5. Agendamento da Prova (Certiverse)

- **Formato:** online, remotamente proctorada — conta em **certiverse.com** (buscar o exame NCA-GENL da NVIDIA)
- **Agendamento:** https://www.certiverse.com/#/checkout/nvidia/store-exam/NCA-GENL
- **Custo:** US$ 125 (vouchers de 50% off em webinars oficiais de certificação; preços podem variar por região/tributação)
- **Antes de agendar:** documento de identidade com foto (nome idêntico ao cadastro), ambiente silencioso/limpo, câmera e microfone funcionando
- **Regras:** máx. **5 tentativas em 12 meses**, **14 dias de espera** entre tentativas, cancelamento/reagendamento até **24 h antes**, agendamento até 60 dias de antecedência, 1 exame por sessão, sem pausas
- **Resultado:** pass/fail na hora (a NVIDIA não publica nota numérica) → badge no **Credly** + certificado opcional
- **Validade:** 2 anos — renovar = refazer a prova na versão vigente

---

## 6. Checklist Final (24–48h antes da prova)

- [ ] Fez **2+ simulados completos** com nota **≥ 70%** (ideal 72–80%) de forma consistente
- [ ] Domina a **arquitetura transformer**: self-attention, Q/K/V, multi-head, encoder/decoder, positional encoding
- [ ] Sabe diferenciar **encoder-only (BERT) × decoder-only (GPT) × encoder-decoder (T5)**
- [ ] Tabela **embedding / tokenização / vector DB / similaridade cosseno** na ponta da língua
- [ ] Técnicas de **prompt engineering**: zero-shot, few-shot, CoT, system prompt, saída estruturada
- [ ] **RAG × fine-tuning × prompt** decorado (RAG não altera pesos; dados que mudam → RAG)
- [ ] **PEFT/LoRA/QLoRA/RLHF** e quando usar cada um
- [ ] **Métricas** decoradas: perplexity (menor melhor), BLEU, ROUGE, BERTScore, faithfulness/groundedness
- [ ] Tabela **problema → peça da stack NVIDIA** revisada (TensorRT-LLM, Triton, NIM, NeMo, cuDF/RAPIDS, NGC, NeMo Retriever/Guardrails)
- [ ] **Trustworthy AI** revisado: bias, alucinação, privacidade/PII, transparência, guardrails
- [ ] Fatos da prova: **US$ 125 · 60 min · 50–60 questões · ~70% · 2 anos · Certiverse · Inglês**
- [ ] Documento com foto válido + nome idêntico ao cadastro do Certiverse
- [ ] **Prova agendada** e ambiente online testado (webcam, microfone, conexão estável)
- [ ] Descansou bem na véspera e entrou 10–15 min antes no ambiente de prova

**Estratégia no dia:** leia a última frase da questão primeiro → identifique o problema (latência, custo, conhecimento, alucinação, privacidade) → elimine opções que resolvem o problema errado → em questões de stack NVIDIA, a opção NVIDIA (NIM/Triton/TensorRT-LLM/NeMo) costuma vencer → cuidado com NEVER/ALWAYS/ONLY → ~1 min/questão, marque e siga.

---

## 7. Recursos Oficiais

| Recurso | Link |
|---------|------|
| Página oficial NCA-GENL | https://www.nvidia.com/en-us/learn/certification/generative-ai-llm-associate/ |
| Study Guide (PDF oficial) | https://nvdam.widen.net/s/rpdddpdgtc/nvt-certification-exam-study-guide-gen-ai-llm-3262644-r7-web |
| Catálogo de certificações NVIDIA | https://www.nvidia.com/en-us/learn/certification/ |
| DLI (cursos gratuitos) | https://learn.nvidia.com/ |
| Registrar/agendar (Certiverse) | https://www.certiverse.com/#/checkout/nvidia/store-exam/NCA-GENL |
| Docs NVIDIA | https://docs.nvidia.com/ |
| NGC Catalog | https://catalog.ngc.nvidia.com |
| Simulado deste repo | `index.html` (30 questões) |
| Apresentação de revisão | `estudo.html` |
| Cola sheet de prova | `quickref.md` |
| Trilha NVIDIA (time) | `../trilhas/trilha-nvidia.md` |

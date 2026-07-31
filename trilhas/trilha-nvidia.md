# Trilha NVIDIA de Certificações — Dados e Inteligência Artificial

> **Atualizado em 2026.** Programa de certificação NVIDIA verificado em julho/2026. A NVIDIA reorganizou o portfólio em dois níveis — **NVIDIA-Certified Associate (NCA)** e **NVIDIA-Certified Professional (NCP)** — com entrega remota proctorada pela **Certiverse** (a partir de abr/2026, migrada do Pearson VUE) e **validade de 2 anos**. Os nomes, códigos, preços e formatos refletem o catálogo vigente em julho/2026 (nvidia.com/en-us/learn/certification).

---

## 0. Resumo executivo — leia isto primeiro

- 🟢 **GRATUITO:** **NVIDIA DLI (Deep Learning Institute)** — dezenas de cursos gratuitos em learn.nvidia.com (filtre por *Price → Free*): *Getting Started with Deep Learning* (CNN/RNN/Transformer), *Generative AI Explained*, **Building RAG Agents with LLMs** (8–10 h, gratuito, com GPU em nuvem), *Fundamentals of Accelerated Computing with CUDA Python* (único curso oficial gratuito de CUDA) e *Accelerate Data Science Workflows with RAPIDS*. Emitem **certificado de conclusão** (não são certificações proctoradas, mas cobrem a maior parte do conteúdo das provas).
- 🟡 **BARATO (< US$ 100):** nenhuma prova NVIDIA tem preço de lista abaixo de US$ 100 — **todas custam ≥ US$ 125**. Mas com os **vouchers de 50% off** distribuídos em webinars oficiais (padrão recorrente em 2026), a **NCA-GENL cai para ~US$ 62,50**, tornando-a a certificação proctorada de IA mais barata do mercado. Sem desconto, ainda é a *entrada* mais barata entre os grandes players (AWS AIF = US$ 100, mas é cloud; NVIDIA é ML/LLM técnico).
- 🔴 **ESSENCIAL:** **NCA-GENL — NVIDIA-Certified Associate: Generative AI with LLMs (US$ 125)** — a credencial de entrada em LLM/GenAI técnico, com a marca NVIDIA, blueprint público e caminho direto para as certificações Professional (NCP-GENL / NCP-AAI).
- **Validade: 2 anos**; renovação **refazendo a prova atual** (sem trilha de renewal em cadeia). Máx. 5 tentativas por 12 meses, 14 dias de espera entre tentativas.
- **Sem pré-requisitos formais** nas provas Associate — apenas recomendações (Python + cursos DLI). As Professional recomendam 2–3 anos de experiência prática.
- **Atenção:** certificado de conclusão de curso DLI ≠ certificação proctorada. No LinkedIn, use "Certificado de conclusão — NVIDIA DLI" para cursos e "NVIDIA-Certified Associate..." apenas para as provas.

---

## 1. Visão geral do ecossistema NVIDIA de certificações

A NVIDIA (diferente das clouds) certifica a **camada de hardware/software de IA**: GPUs (CUDA, Tensor Cores), inferência otimizada (TensorRT, Triton), treinamento distribuído (NeMo, Nemotron), RAG/agentes e infraestrutura de data center para IA. O portfólio 2026 tem **dois níveis**:

| Nível | Perfil | Duração / Questões | Preço |
|---|---|---|---|
| **Associate (NCA)** | Fundamentos, entry-level | 1 h / 50–60 questões | **US$ 125** |
| **Professional (NCP)** — software/GenAI | Experiência técnica real (LLM, agentes, data science) | 1,5–2 h / 60–75 questões | **US$ 200** |
| **Professional (NCP)** — infra/operacional | Engenheiros de cluster DGX/HGX, redes, ops | 2 h / 70–75 questões | **US$ 400–500** |

**Catálogo vigente (jul/2026), por código:**

| Certificação | Código | Foco | Preço |
|---|---|---|---|
| Associate: Generative AI with LLMs | **NCA-GENL** | LLMs, transformers, prompt, RAG, agentes, otimização | US$ 125 |
| Associate: AI Infrastructure and Operations | **NCA-AIIO** | Data center, GPU vs CPU, cluster, scheduling | US$ 125 |
| Associate: Generative AI Multimodal | **NCA-GENM** | GenAI texto/imagem/áudio | US$ 125 |
| Associate: Accelerated Data Science | **NCA-ADS** | RAPIDS, cuDF, cuML, Dask (disponibilidade varia) | US$ 125 |
| Professional: Generative AI LLMs | **NCP-GENL** | Treino, fine-tuning (LoRA/QLoRA), TensorRT-LLM, NIM/NeMo | US$ 200 |
| Professional: Agentic AI | **NCP-AAI** | Agentes, orquestração, NeMo/NIM | US$ 200 |
| Professional: Accelerated Data Science | **NCP-ADS** | RAPIDS em produção | US$ 200 |
| Professional: OpenUSD Development | **NCP-OUSD** | Pipelines 3D/Omniverse | US$ 200 |
| Professional: AI Infrastructure | **NCP-AII** | Bring-up de DGX/HGX, clusters, validação | US$ 400 |
| Professional: AI Operations | **NCP-AIO** | Operação day-2 de clusters | US$ 500 |
| Professional: AI Networking | **NCP-AIN** | InfiniBand, Spectrum-X | US$ 400 |

**Fatos-chave do programa (2026):**

- **Formato:** provas online **remotamente proctoradas via Certiverse** (criar conta no certiverse.com/nvidia), questões de múltipla escolha e múltipla seleção (sem labs hands-on nas provas atuais — componentes práticos estão em preview para o nível Professional no pós-GTC 2026). Resultado é **pass/fail** — a NVIDIA **não publica nota numérica**; relatos da comunidade convergem para ~70% de corte.
- **Pré-requisitos:** nenhum formal nas Associate (recomendações: Python + cursos DLI). Professional: 2–3 anos de experiência prática no domínio (recomendado).
- **Preparação oficial:** **blueprints públicos** (pesos de domínio) + **study guide** por exame + cursos DLI recomendados (self-paced US$ 30–90; workshops ILT ~US$ 500). Não há simulados oficiais pagos da NVIDIA.
- **Descontos:** cupons de 50% off em webinars oficiais de certificação; preços variam por região e podem ter impostos no checkout.

---

## 2. Trilha NVIDIA focada em IA (ênfase) — o caminho principal

A NVIDIA posiciona a trilha como o **"saber fazer" da camada de modelo/hardware**: entender LLMs por dentro (attention, embeddings, RAG, fine-tuning) e executá-los de forma otimizada em GPU — conteúdo que as certs de nuvem só arranham. A trilha abaixo reflete isso.

### Fase 1 — Fundamentos gratuitos (GRATUITO, sem prova)
**NVIDIA DLI — cursos gratuitos com certificado de conclusão** (learn.nvidia.com, filtro *Price → Free*)

- Pré-requisito: nenhum. Custo: **US$ 0**. Esforço total do caminho recomendado: **20–40 h**.
- Sequência recomendada para dados/IA:
  1. **Getting Started with Deep Learning** — CNN, RNN e Transformer em um único curso, com GPU em nuvem (4–6 h).
  2. **Generative AI Explained** — LLMs + modelos de difusão, sem código (1 h; bom para internalizar conceitos).
  3. **Building RAG Agents with LLMs** — o mais valioso da trilha: RAG end-to-end com NeMo + LangChain, vector DB (FAISS), deploy com LangServe (8–10 h).
  4. **Fundamentals of Accelerated Computing with CUDA Python** — o único ponto de entrada oficial gratuito em CUDA (2–4 h).
  5. **Accelerate Data Science Workflows with RAPIDS** — pandas/cuDF em GPU (2–4 h).
  6. Complemente com a **série gratuita "Fundamentals of ..."** e vídeos on-demand do NVIDIA Developer.
- ⚠️ Certificado de conclusão DLI **NÃO** é certificação proctorada — use como preparação e evidência de hands-on, não como "NVIDIA Certified".

### Fase 2 — Nível Associate (ESSENCIAL)
**NCA-GENL — NVIDIA-Certified Associate: Generative AI with LLMs** — US$ 125 · 60 min · 50–60 questões · pass/fail

- Perfil: quem desenvolve, integra e mantém aplicações com LLMs (data scientists, ML/AI engineers, soluções com GenAI).
- Domínios (blueprint oficial): **Core ML/AI Knowledge 30%** · **Software Development 24%** · **Experimentation 22%** · **Data Analysis & Visualization 14%** · **Trustworthy AI 10%**.
- Conteúdo técnico: transformer architecture (attention, encoder/decoder), embeddings (Word2Vec), NLP/LLMs, prompt engineering, RAG, fine-tuning/PEFT, Hugging Face + transformers API, LangChain/LangGraph, e a stack NVIDIA (TensorRT, Triton, NeMo, cuDF, DGX/AI Enterprise) em ~40% das questões.
- Preparação oficial: curso self-paced **S-FX-26** ("Building LLM Apps") e workshop **C-FX-09**; blog "Getting Started with LLMs for Enterprise", "What is RAG?", "Running your Own LLM".
- Esforço: **30–50 h** | Dificuldade: 2–3/5 | Pré-requisito recomendado: Fase 1.
- **É a certificação central da trilha para o squad**: LLM técnico, não amarrada a cloud, pelo menor custo do mercado.

**NCA-AIIO — NVIDIA-Certified Associate: AI Infrastructure and Operations** — US$ 125 · 60 min · 50 questões

- Perfil: quem trabalha com infra de IA (data center, DevOps, arquitetura) e quer entender GPU como recurso de compute.
- Domínios: accelerated computing use cases, ML/DL fundamentals, **GPU vs CPU architecture**, software stack NVIDIA (CUDA, cuDNN, containers NGC), cluster scheduling, virtualização de aceleradores.
- Esforço: **25–40 h** | Dificuldade: 2/5 | Pré-requisito recomendado: noções de data center.
- Para o squad: é a *via infra* — substitui/complementa a visão cloud para quem opera modelos em GPU on-premise/cloud. Sucessora do antigo "AI Infrastructure Associate".

**NCA-ADS (alternativa, data science)** — US$ 125 · RAPIDS/cuDF/cuML. Útil para quem quer acelerar data science com GPU, mas tem menor disponibilidade regional e é periférico para a trilha de IA.

### Fase 3 — Especialização Professional (evolução)
**NCP-GENL — NVIDIA-Certified Professional: Generative AI LLMs** — US$ 200 · 120 min · 60–70 questões

- Perfil: engenheiros que projetam, treinam, otimizam e **colocam LLMs em produção** (LLM engineer).
- Domínios (2026): arquiteturas transformer e LLM fundamentals, **treinamento distribuído** (multi-GPU, Megatron-LM, DeepSpeed), **fine-tuning** (PEFT, LoRA, QLoRA), prompt engineering avançado, **RAG e mitigação de alucinação**, avaliação/profiling de modelos, **deploy com NIM, NeMo e TensorRT-LLM** (modelo de referência: Nemotron 3).
- Esforço: **60–100 h** | Dificuldade: 4/5 | Recomendado após NCA-GENL + 2–3 anos com LLMs em produção.

**NCP-AAI — NVIDIA-Certified Professional: Agentic AI** — US$ 200 · 90–120 min

- Perfil: quem constrói agentes que raciocinam, planejam e agem (multi-agente, memória, ferramentas).
- Domínios: agent architecture/design, development, evaluation, deployment/scaling, cognition/memory, **integração ao ecossistema NVIDIA (NeMo, NIM, Triton, TensorRT-LLM)**, monitoramento e guardrails.
- Esforço: **50–80 h** | Dificuldade: 3–4/5 | É o passo natural dado que **IA generativa/agentes é o topo da demanda 2026**.

**NCP-AII (via infra, opcional)** — US$ 400 · 120 min · 70–75 questões. Bring-up de DGX/HGX, NVLink, Base Command Manager, validação de cluster (NCCL, HPL, DCGM). Só para quem opera clusters de verdade.

### Resumo da trilha de IA

| Fase | Certificação | Código | Nível | Status 2026 | Esforço |
|---|---|---|---|---|---|
| 1 | NVIDIA DLI (cursos gratuitos) | — | Fundamentos | ✅ Gratuito | 20–40 h |
| 2 | Associate: Generative AI with LLMs | NCA-GENL | Associate | ✅ Disponível | 30–50 h |
| 2 (alt.) | Associate: AI Infra & Operations | NCA-AIIO | Associate | ✅ Disponível | 25–40 h |
| 3 | Professional: Generative AI LLMs | NCP-GENL | Profissional | ✅ Disponível | 60–100 h |
| 3 (alt.) | Professional: Agentic AI | NCP-AAI | Profissional | ✅ Disponível | 50–80 h |
| 3 (infra) | Professional: AI Infrastructure | NCP-AII | Profissional | ✅ Disponível | 80–120 h |

---

## 3. NVIDIA no portfólio de nuvens (AWS / Azure / GCP / Databricks)

A certificação NVIDIA **não substitui** certificações de nuvem — ela certifica a **camada de modelo/hardware que roda dentro de qualquer nuvem**:

- **Toda nuvem usa GPUs NVIDIA.** Instâncias AWS EC2 `p4`/`g5` (A100/L4/L40S), Azure ND-series (A100/H100) e GCP A3/A2 (H100/A100) são hardware NVIDIA. A cert NVIDIA valida o *saber usar* esse hardware (CUDA, TensorRT, RAPIDS) por baixo do que a AWS/Azure/GCP certificam por cima (serviços gerenciados, IAM, rede).
- **Serviços gerenciados das clouds rodam stack NVIDIA** (ex.: AWS SageMaker, Azure ML usam containers NGC). A trilha NVIDIA é o complemento "baixo nível"; a cloud é o "alto nível".
- **Relação com a trilha Databricks:** NVIDIA RAPIDS acelera Spark/pandas (GPU); a cert NVIDIA NCA-ADS é o análogo GPU-centric da trilha Databricks para data science.
- **Relação com Anthropic/OpenAI:** a certificação NVIDIA testa o *motor* (treino, otimização, inferência, RAG infra); as certificações de modelo testam a *aplicação* (API, tool use, agentes). São complementares: NVIDIA = como o modelo roda; Anthropic = como o aplicativo usa o modelo.

**Visão prática para o squad Dados & IA:**
```
GPU/hardware (NVIDIA)  +  Nuvem (um hyperscaler)  +  Modelo (Anthropic/OpenAI)
   Cert NVIDIA              Cert AWS/Azure/GCP        Cert do frontier lab
   └─ CUDA, TensorRT,  └─ serviços gerenciados,   └─ API, tool use, RAG, agentes
        RAPIDS, NeMo        IAM, MLOps cloud
```
A ordem recomendada para o squad: **NVIDIA DLI grátis + NCA-GENL (fundamento LLM técnico, US$ 125) → cloud (se o alvo for vaga de nuvem) → especialização de modelo**. Para quem não quer nuvem, NVIDIA + certificação de modelo (ex.: Anthropic) cobre o ciclo "modelo roda + aplicativo usa" sem depender de hyperscaler.

---

## 4. Detalhamento por certificação

| Certificação | Código | Nível | Duração / Questões | Preço | Pré-requisitos | Esforço estimado |
|---|---|---|---|---|---|---|
| NVIDIA DLI (cursos) | — | Fundamentos | autopaced / dezenas | **US$ 0** | Nenhum | 20–40 h |
| Associate: GenAI with LLMs | NCA-GENL | Associate | 60 min / 50–60 | US$ 125 | Nenhum (DLI recomendado) | 30–50 h |
| Associate: AI Infra & Ops | NCA-AIIO | Associate | 60 min / 50 | US$ 125 | Nenhum (noções de DC) | 25–40 h |
| Associate: GenAI Multimodal | NCA-GENM | Associate | 60 min / 50–60 | US$ 125 | Nenhum | 25–40 h |
| Associate: Accel. Data Science | NCA-ADS | Associate | 60 min / 50–60 | US$ 125 | Nenhum | 20–40 h |
| Professional: GenAI LLMs | NCP-GENL | Profissional | 120 min / 60–70 | US$ 200 | 2–3 anos com LLMs | 60–100 h |
| Professional: Agentic AI | NCP-AAI | Profissional | 90–120 min / ~60–75 | US$ 200 | 1–2 anos com agentes | 50–80 h |
| Professional: Accel. Data Science | NCP-ADS | Profissional | 120 min / 60–75 | US$ 200 | 2+ anos com RAPIDS | 60–90 h |
| Professional: AI Infrastructure | NCP-AII | Profissional | 120 min / 70–75 | US$ 400 | 2–3 anos em data center | 80–120 h |
| Professional: AI Operations | NCP-AIO | Profissional | 120 min / ~70–75 | US$ 500 | 2–3 anos operando clusters | 80–120 h |

**Recursos oficiais por exame:**

- **Blueprint oficial + Study Guide (PDF)** em cada página de exame — pesos de domínio, escopo e formatos. É o documento mais útil para preparar.
- **Cursos DLI recomendados por exame** (ex.: NCA-GENL → S-FX-26 self-paced e C-FX-09 workshop; ambos com labs em GPU na nuvem). Self-paced pagos ~US$ 30–90; gratuitos no filtro *Price → Free*.
- **Webinars oficiais de certificação** (incl. o "What's New With NVIDIA Certification in 2026" e os de preparação com questões de exemplo e cupom de desconto).
- **docs.nvidia.com** (TensorRT-LLM, NeMo, NIM, Triton, CUDA) e **developer.nvidia.com/blog** (RAG, LLMs para enterprise, "Running your Own LLM").
- **NVIDIA Academy (NVIDIA Learn)** — trilhas curadas por área (GenAI, data science, accelerated computing) ligando cursos às certificações.
- **Materiais de terceiros:** guias e simulados (Whizlabs, Preporato, CertificationPractice, freeCodeCamp/ExamPro para NCA-AIIO, Udemy para NCP-AII). Use com cautela — preços de exame e blueprint mudam.

---

## 5. Ponto de junção entre as trilhas

```
NVIDIA DLI (US$ 0)
   │
   ├── NCA-GENL (LLMs) ──► NCP-GENL (LLM em produção) ──► NCP-AAI (agentes)
   │
   ├── NCA-AIIO (infra) ──► NCP-AII (cluster DGX/HGX) / NCP-AIO (ops)
   │
   └── NCA-ADS (RAPIDS) ──► NCP-ADS (data science em GPU)
                                     │
   Complementares (camada acima):    ├── Cloud (AWS/Azure/GCP — serviços gerenciados)
                                     └── Modelo (Anthropic/OpenAI — aplicação/agentes)
```

- **NCA-GENL → NCP-GENL → NCP-AAI** é o caminho de IA de maior valor em 2026 (LLMs → produção → agentes), fechando o ciclo "entender, otimizar e colocar LLM em produção em GPU".
- As certificações **não se renovam em cadeia** — cada uma vale 2 anos e exige refazer a prova para renovar.
- Certificação de nuvem continua sendo exigida em vagas de arquitetura/infra cloud; a NVIDIA agrega **profundidade em GPU/LLM**, não substitui.

---

## 6. Componentes-chave que caem na prova

| Componente | Papel na trilha NVIDIA | Onde cai |
|---|---|---|
| **Transformers / attention** | Arquitetura base dos LLMs: self-attention, encoder/decoder, "Attention Is All You Need" | NCA-GENL, NCP-GENL |
| **Embeddings** | Representação vetorial de texto (Word2Vec), vetores de contexto, busca semântica | NCA-GENL |
| **RAG** | Recuperação de conhecimento proprietário + injeção em contexto; mitigação de alucinação | NCA-GENL, NCP-GENL, NCP-AAI, DLI |
| **Prompt engineering** | Zero/few-shot, chain-of-thought, saída estruturada, P-tuning | NCA-GENL, NCP-GENL |
| **Fine-tuning / PEFT** | LoRA, QLoRA, adaptadores de baixo posto; quando usar vs. RAG | NCP-GENL, NCA-GENL |
| **Agentes** | Raciocínio, planejamento, memória, orquestração multi-agente | NCP-AAI |
| **GPU / CUDA / Tensor Cores** | Computação paralela, aceleração de matmul, memória GPU, nvcc/CUDA Python | NCA-GENL, NCA-AIIO, NCP-AII |
| **TensorRT / TensorRT-LLM** | Otimização de inferência (quantização, kernels fusionados), NVFP4 | NCA-GENL (parte), NCP-GENL |
| **Triton / NIM** | Servir modelos em produção; microserviços de inferência | NCP-GENL, NCP-AAI |
| **NeMo / Nemotron** | Framework de treino/fine-tuning/guarda-corpos; modelo de referência Nemotron 3 | NCP-GENL, NCP-AAI |
| **RAPIDS (cuDF/cuML/cuGraph)** | Data science acelerado por GPU, pandas em GPU | NCA-ADS, NCP-ADS |
| **Data center / cluster** | DGX/HGX, NVLink, InfiniBand, job scheduling, virtualização GPU | NCA-AIIO, NCP-AII, NCP-AIO |
| **Trustworthy AI** | Bias, privacidade, uso responsável, guarda-corpos | NCA-GENL (10%), NCP-AAI |

---

## 7. Plano de renovação (validade — 2 anos)

Todas as certificações NVIDIA valem **2 anos** a partir da emissão. Detalhes:

- ✅ **Renovar** = refazer a prova na versão vigente (não há assessment gratuito nem renewal em cadeia).
- ❌ **Deixar expirar** = fazer a prova novamente (pagando a taxa integral). Não há caminho de recertificação sem exame hoje (a NVIDIA sinalizou que pode abrir rotas de upgrade por trilha).
- 📌 **Limites por ano:** máximo de **5 tentativas por exame em 12 meses** (contados da compra da 1ª) e **14 dias de espera** entre tentativas; cancelamento/reagendamento até 24 h antes; agendamento até 60 dias de antecedência; 1 exame por sessão; sem pausas em prova proctorada remota.

**Checklist de renovação:**
- [ ] Anotar a data de expiração de cada badge no Credly
- [ ] Acompanhar mudanças de blueprint (~6 meses antes do vencimento, revisar o exame na versão vigente)
- [ ] Se a tecnologia mudou (ex.: nova geração de GPU/LLM), refazer os cursos DLI recomendados antes de retomar a prova

---

## 8. Dicas específicas de prova (dados/IA)

**Gerais:**
- Leia o **blueprint + study guide** de cada prova — os pesos definem onde investir (ex.: NCA-GENL concentra 76% em Core ML/AI + Software Dev + Experimentation; NCP-AII é 64% em bring-up e validação de cluster).
- A NVIDIA **não publica nota de corte** (pass/fail); a comunidade converge para **~70%**. Errar ~25–30% ainda passa, mas a prova é rápida (50–60 questões em 60 min → ~1 min/questão no Associate).
- Provas testam **compreensão e cenário**, não decoreba de flags: entenda *por que* atenção paraleliza em GPU, *quando* usar RAG vs fine-tuning, e qual componente da stack resolve o problema (TensorRT para latência, NIM para deploy, NeMo para treino).
- Inglês é o idioma do exame (alguns em chinês simplificado); peça acomodação de tempo se necessário.

**NCA-GENL:** domine transformer (attention, encoder/decoder), embeddings, prompt engineering (zero/few-shot, CoT), RAG (quando usar, pipeline de recuperação), fine-tuning/PEFT vs RAG, e o básico da stack NVIDIA (TensorRT/Triton, NeMo, cuDF) em ~40% das questões. Python e Hugging Face transformers são pré-requisito de facto.

**NCA-AIIO:** foco em GPU vs CPU (por que GPU acelera matmul), software stack (CUDA, cuDNN, NGC), scheduling e virtualização. Sem programação pesada — mais arquitetura de infra.

**NCP-GENL:** enfoque em **produção**: treinamento distribuído (paralelismo de dados/modelo/tensor, Megatron, DeepSpeed), PEFT (LoRA/QLoRA), **otimização de inferência (TensorRT-LLM, quantização NVFP4)**, deploy com **NIM/NeMo**, avaliação (evals, métricas) e profiling (tokens/s, latência, custo).

**NCP-AAI:** arquitetura de agentes (raciocínio, planejamento, memória, ferramentas), orquestração multi-agente, **integração NeMo/NIM**, avaliação de agentes e guarda-corpos de segurança.

**Custos totais da trilha completa de IA (sem desconto):** DLI $0 + NCA-GENL $125 + NCP-GENL $200 + NCP-AAI $200 = **US$ 525** (sem infra). Com cupom de 50% off nos Associates ≈ **US$ 462**.
**Trilha essencial para o squad (DLI grátis + NCA-GENL):** **US$ 125** (ou ~US$ 62,50 com voucher de webinar).

---

## Benchmarks e Comparações

### 1. Benchmark interno da trilha NVIDIA

| Certificação | Código | Esforço (h) | Custo | Dificuldade (1–5) | Tempo típico de preparo |
|---|---|---|---|---|---|
| NVIDIA DLI (cursos gratuitos) | — | 20–40 h | **US$ 0** | 1–2 | 2–4 semanas |
| Associate: GenAI with LLMs | NCA-GENL | 30–50 h | US$ 125 | 2–3 | 4–6 semanas |
| Associate: AI Infra & Operations | NCA-AIIO | 25–40 h | US$ 125 | 2 | 3–5 semanas |
| Professional: GenAI LLMs | NCP-GENL | 60–100 h | US$ 200 | 4 | 2–3 meses |
| Professional: Agentic AI | NCP-AAI | 50–80 h | US$ 200 | 3–4 | 1,5–2 meses |
| Professional: AI Infrastructure | NCP-AII | 80–120 h | US$ 400 | 4–5 | 3+ meses |

### 2. Comparação com o padrão do time

| Métrica | AWS | Azure | GCP | Databricks | Anthropic | Copilot | **NVIDIA** |
|---|---|---|---|---|---|---|---|
| Esforço trilha IA completa | ~410–530 h | ~175–255 h | ~105–165 h | ~150–250 h | ~80–180 h | ~40–120 h | **~30–80 h** (essencial: DLI + 1–2 Associate) |
| Custo trilha IA completa | ~US$ 400–650 | ~US$ 363–528 | ~US$ 398–523 | ~US$ 200–400 | ~US$ 224–524 | ~US$ 99–495 | **~US$ 125–250** (sem desconto; ~US$ 62,50 com voucher) |
| 1ª certificação de IA | AIF-C01 (50–70 h) | AI-901 (20–30 h) | GenAI Leader (10–20 h) | Fundamentals | Academy (gratuito) | Copilot/Core | **DLI (gratuito, 20–40 h)** |
| Dificuldade das provas | Média-alta | Média | Alta | Média | Média (CCAR-P alta) | Baixa-média | **Média (Associate fácil; Professional alta)** |
| Reconhecimento de mercado | Muito alto | Alto | Alto | Alto (databricks-heavy) | Em ascensão (2026) | Alto (Microsoft) | **Alto em vagas de GPU/ML/LLM; menor em nuvem** |
| Renovação | 3 anos | 1 ano | 3 anos (renewal) | 1 ano (renewal) | 12 meses, gratuita | Anual/recert | **2 anos, refazendo a prova** |
| Salário médio EUA (2026) | Alto | Alto | Topo | Alto | Combinado com cloud = alto | Alto | **Alto em roles de GPU/LLM/infra de IA** |
| Melhor para | Cloud-native, mercado amplo | Enterprise Microsoft | Data/ML profundo | Lakehouse + IA | Profundidade em LLM/agentes | IA no ecossistema MS | **LLM/ML técnico, GPU, custo baixo, não-cloud** |

> **Nota de honestidade:** os números NVIDIA consideram a **trilha essencial** (DLI gratuita + 1–2 provas Associate, cenário típico 2026). A trilha Professional completa de software (NCA-GENL + NCP-GENL + NCP-AAI) custa ~US$ 525 e ~140–230 h — comparável a uma trilha de nuvem, mas em um escopo de GPU/LLM que as nuvens não cobrem.

### 3. Benchmark de mercado IA 2026 (ordem de demanda)

IA generativa/agentes > engenharia de dados > ML/MLOps > analytics

### 4. Quando escolher NVIDIA vs demais

| Perfil | Recomendação |
|---|---|
| Quer proficiência técnica real em LLMs/ML sem depender de cloud (hardware agnóstico) | **NVIDIA primeiro** (DLI + NCA-GENL) — menor esforço/custo para "entender LLM por dentro" |
| Trabalha/opera GPU em produção (inferência, treino, RAG em escala, clusters) | **NVIDIA NCP-GENL / NCP-AAI** — a única que certifica otimização de GPU (TensorRT-LLM, NIM, NeMo) |
| Custo é o recurso mais escasso | **NVIDIA** (~US$ 125 por prova vs ~US$ 363–650 das clouds; DLI gratuito) |
| Tempo é o recurso mais escasso | **NVIDIA** (~30–80 h para a trilha essencial) |
| Vagas/alvo de **nuvem** (AWS/Azure/GCP) ou arquitetura enterprise cloud | **Cloud primeiro** (AWS/Azure/GCP) + NVIDIA como diferencial técnico |
| Ecossistema Microsoft/enterprise | Copilot/Azure primeiro; NVIDIA complementa o lado GPU |
| Lakehouse + data engineering massivo | **Databricks**; NVIDIA (NCA-ADS/RAPIDS) para acelerar data science em GPU |
| Construção de apps/agentes com API de modelo (Anthropic/OpenAI) | **Certificação do modelo** (ex.: Anthropic) + NVIDIA para a camada de inferência/infra |
| Já certificado em cloud e quer profundidade em LLM | **NVIDIA como especialização de hardware/modelo** — complementa, não substitui |

### 5. Ponto de vista NVIDIA

- **Onde vence:** foco 100% em **ML/LLM técnico e GPU** — testa o que o mercado de 2026 mais valoriza (transformers, RAG, agentes, fine-tuning, inferência otimizada) com profundidade que as certs de nuvem não têm; **não amarrada a nenhum hyperscaler** (hardware agnóstico — vale para AWS, Azure, GCP, on-prem e DGX); **custo baixo** (Associate US$ 125, o mais barato do mercado de provas proctoradas de IA, com vouchers de 50% off e DLI gratuito); **blueprint público** e material oficial hands-on de alta qualidade (labs em GPU na nuvem); marca NVIDIA = credibilidade no auge da "bolha de infraestrutura de IA" em 2026.
- **Onde perde:** **não é certificação de nuvem** (não cobre IAM, rede cloud, serviços gerenciados, MLOps cloud) — para vaga de arquitetura cloud, AWS/Azure/GCP ainda vencem; **reconhecimento menor em vagas de nuvem/enterprise** e em filtros de RH não técnicos (o programa NCA/NCP é relativamente novo — a expansão forte é de 2024–2026); **pouco material de terceiros** de qualidade (simulados oficiais não existem; ecossistema de treino bem menor que AWS/Azure); **nota de corte não publicada** e resultado pass/fail (dificulta saber "quão perto" se está); renovação **refazendo a prova** a cada 2 anos; nível Professional exige experiência real (não é "só estudar").

---

*Fonte: nvidia.com/en-us/learn/certification/ (catálogo e políticas, jul/2026), páginas oficiais NCA-GENL/NCA-AIIO/NCA-GENM/NCA-ADS/NCP-GENL/NCP-AAI/NCP-AII/NCP-AIO, learn.nvidia.com (DLI — cursos gratuitos e pagos), docs.nvidia.com (TensorRT-LLM, NeMo, NIM), guias da comunidade (CertificationPractice, FlashGenius, Preporato, examcert.app, freeCodeCamp/ExamPro). Preços podem variar por região/tributação e mudam sem aviso — confirme sempre a página oficial do exame antes de agendar.*

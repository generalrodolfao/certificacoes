# Banco de Questões — Trilha NVIDIA de Certificações (Dados & IA)

> **Atualizado em 2026.** Questões de múltipla escolha (4 alternativas) cobrindo o programa NVIDIA 2026 (NCA-GENL, NCA-AIIO, NCP-GENL, NCP-AAI, NCP-AII), LLMs/transformers, embeddings, RAG, prompt engineering, agentes, computação paralela em GPU (CUDA, Tensor Cores, TensorRT), stack NVIDIA (NeMo, NIM, Triton) e o ecossistema de certificação (validade, renovação, DLTP/NVAITC). Nível de dificuldade misto (fácil/médio/difícil), com cenários práticos de dados/IA. Fatos alinhados ao catálogo vigente em julho/2026.

---

## Questão 1 — Programa de certificação NVIDIA 2026 (fácil)

**Pergunta:** Em 2026, a NVIDIA reorganizou seu programa de certificações em dois níveis. Quais são eles e qual o preço típico de cada um?

- A) Foundational e Associate, custando US$ 100 e US$ 150 respectivamente
- B) Associate (NCA) e Professional (NCP), com as provas Associate a US$ 125 e as Professional a US$ 200 (software/GenAI) ou US$ 400–500 (infra/rede)
- C) Associate e Expert, custando US$ 200 e US$ 500
- D) Apenas um nível único (Professional), custando US$ 300

**Resposta:** B — O portfólio 2026 tem **NVIDIA-Certified Associate (NCA)** — 1 h, 50–60 questões, **US$ 125** — e **NVIDIA-Certified Professional (NCP)** — 90–120 min, 60–75 questões, **US$ 200** para software/GenAI (NCP-GENL, NCP-AAI, NCP-ADS) e **US$ 400–500** para infra/rede/ops (NCP-AII, NCP-AIN, NCP-AIO).

---

## Questão 2 — NCA-GENL: formato da prova (médio)

**Pergunta:** A respeito do formato do exame NVIDIA-Certified Associate: Generative AI with LLMs (NCA-GENL), qual afirmação está correta?

- A) 120 questões, 180 minutos, nota de corte 800/1000, presencial
- B) 50–60 questões, 60 minutos, entrega online com proctor remoto via Certiverse, resultado pass/fail (a NVIDIA não publica nota numérica)
- C) 30 questões dissertativas com laboratório prático obrigatório em GPU
- D) 75 questões, 90 minutos, entregue pela Pearson VUE com labs hands-on

**Resposta:** B — A NCA-GENL tem **50–60 questões de múltipla escolha/seleção em 60 minutos**, remota proctorada pela **Certiverse** (a partir de abr/2026). O resultado é **pass/fail** sem nota numérica publicada (comunidade estima corte ~70%). As provas atuais **não** têm labs hands-on — componentes práticos estão só em preview para o nível Professional.

---

## Questão 3 — NCA-GENL: domínios do blueprint (médio)

**Pergunta:** Qual domínio tem o MAIOR peso no blueprint oficial da NCA-GENL em 2026?

- A) Software Development
- B) Data Analysis and Visualization
- C) Core Machine Learning and AI Knowledge
- D) Trustworthy AI

**Resposta:** C — **Core Machine Learning and AI Knowledge tem 30%** do exame, seguido de Software Development (24%), Experimentation (22%), Data Analysis & Visualization (14%) e Trustworthy AI (10%). Ou seja, ~76% da prova concentra-se em fundamentos de ML/LLM, construção de software com modelos e experimentação.

---

## Questão 4 — Validade e renovação (médio)

**Pergunta:** Você passou na NCA-GENL e recebeu o badge no Credly. Segundo a política vigente da NVIDIA, o que é preciso para manter a credencial ativa?

- A) Válida por 3 anos; renovação por assessment gratuito
- B) Válida por 2 anos; recertificação refazendo a prova na versão vigente
- C) Válida por tempo indeterminado; não há renovação
- D) Válida por 1 ano; renovação em cadeia (passar em uma prova renova as demais)

**Resposta:** B — As certificações NVIDIA valem **2 anos** e a recertificação exige **refazer o exame na versão vigente** (não há assessment gratuito nem renovação em cadeia). Há também limite de **5 tentativas por exame em 12 meses** e **14 dias de espera** entre tentativas.

---

## Questão 5 — Transformers: atenção e paralelização (médio)

**Pergunta:** No paper "Attention Is All You Need", o mecanismo de self-attention é central para os transformers. Por que esse mecanismo é especialmente adequado para aceleração em GPUs NVIDIA?

- A) Porque elimina a necessidade de treinamento, rodando apenas com regras explícitas
- B) Porque o cálculo das operações de atenção (Q·K^T, softmax, ·V) reduz-se a multiplicações de matrizes, que são altamente paralelizáveis nos Tensor Cores das GPUs
- C) Porque a atenção é um algoritmo puramente sequencial que usa apenas a CPU
- D) Porque o mecanismo substitui as GPUs por memória cache dedicada

**Resposta:** B — O self-attention calcula produtos de matrizes (Q·K^T, depois ·V) sobre sequências, operações **massivamente paralelas** que mapeiam diretamente para os **Tensor Cores** e o modelo de programação SIMT/CUDA. É esse paralelismo que permite treinar/inferir LLMs em GPUs — o que as certificações NVIDIA (NCA-GENL/NCP-GENL) e cursos DLI cobrem.

---

## Questão 6 — Embeddings: representação de texto (fácil)

**Pergunta:** Qual é o papel dos embeddings (ex.: Word2Vec, modelos de sentence-embeddings) em um pipeline de RAG?

- A) Substituir o LLM na geração das respostas
- B) Representar textos e documentos como vetores densos em um espaço semântico, permitindo busca por similaridade (coseno/vetorial) na etapa de recuperação
- C) Criptografar os dados antes do treinamento
- D) Aumentar a janela de contexto do modelo sem custo

**Resposta:** B — Embeddings transformam textos em **vetores numéricos que preservam similaridade semântica**; a busca vetorial por proximidade (ex.: cosseno) recupera os trechos relevantes que serão injetados no contexto do LLM. É a base da etapa de *retrieval* no RAG, que cai nas provas NCA-GENL/NCP-GENL e no curso DLI *Building RAG Agents with LLMs*.

---

## Questão 7 — RAG: quando usar vs fine-tuning (médio)

**Pergunta:** Uma empresa quer que um assistente responda com base em milhares de documentos técnicos que mudam semanalmente, citando as fontes. Qual abordagem com LLM é a mais adequada?

- A) Fine-tuning completo do modelo a cada atualização semanal
- B) RAG: embeddings dos documentos + busca vetorial + injeção dos trechos relevantes no contexto, sem retreinar
- C) Enviar todos os documentos inteiros em todo request
- D) Depender apenas do conhecimento de treino do modelo

**Resposta:** B — **RAG** recupera os trechos relevantes (via embeddings/busca vetorial) e os injeta no contexto — ideal para conteúdo dinâmico e citações, sem custo de retreino. Fine-tuning (A) não acompanha atualização semanal e é caro; (C) estoura contexto/custo/latência; (D) gera alucinação sem acesso aos documentos atuais.

---

## Questão 8 — Prompt engineering: few-shot vs zero-shot (fácil)

**Pergunta:** Em um prompt few-shot para um LLM, o que o usuário fornece e qual o objetivo?

- A) Apenas a instrução, sem exemplos; o modelo descobre o padrão sozinho
- B) Alguns exemplos de entrada-saída desejada para o modelo seguir o padrão sem atualizar os pesos
- C) Um conjunto completo de dados rotulados para treinamento do zero
- D) O código-fonte dos pesos do modelo para ajuste manual

**Resposta:** B — **Few-shot** injeta um pequeno conjunto de exemplos (input → output esperado) no próprio prompt, guiando o modelo a imitar o padrão **sem atualização de pesos** (in-context learning). Zero-shot (A) não usa exemplos; (C) descreve treinamento; (D) é inviável e desnecessário. Prompt engineering (zero/few-shot, CoT) é domínio cobrado na NCA-GENL.

---

## Questão 9 — Agentes: raciocínio, memória e ferramentas (médio)

**Pergunta:** No contexto da certificação NVIDIA Professional Agentic AI (NCP-AAI), quais são os componentes essenciais de um agente de IA em produção?

- A) Apenas um modelo de linguagem sem acesso a ferramentas
- B) Modelo + ciclo de raciocínio/planejamento + chamada de ferramentas (tool use) + memória + avaliação e guarda-corpos (guardrails)
- C) Um pipeline estático de prompts sem loop
- D) Um banco de dados vetorial isolado, sem geração

**Resposta:** B — Um agente combina o LLM com um **loop de raciocínio-planejamento-ação**, **chamada de ferramentas**, **memória** (entre sessões/tarefas), **avaliação** e **guarda-corpos de segurança**. A NCP-AAI testa exatamente esse ciclo (agent architecture, cognition/memory, evaluation, deployment, NVIDIA platform com NeMo/NIM).

---

## Questão 10 — GPU: Tensor Cores e CUDA (médio)

**Pergunta:** Qual é a função dos Tensor Cores presentes nas GPUs NVIDIA (ex.: A100, H100, RTX) e como eles se relacionam à programação em CUDA?

- A) Renderizar gráficos exclusivamente, sem uso para IA
- B) Executar operações de multiplicação de matrizes e acumulação (matmul) em precisão reduzida (ex.: FP16/FP8/BF16) de forma acelerada por hardware, dentro de kernels CUDA
- C) Substituir a CPU em toda a lógica de negócio da aplicação
- D) Apenas armazenar cache de pesos do modelo, sem acelerar cálculo

**Resposta:** B — **Tensor Cores** são unidades de hardware dedicadas a **matmul em precisão mista** (FP16/FP8/BF16, e NVFP4 nas GPUs Blackwell), acelerando o treino e a inferência de redes neurais. Eles são acionados a partir de **kernels CUDA** (ex.: cuBLAS, ou frameworks como PyTorch/TensorRT). Cobrir isso é o núcleo das certificações de IA/infra da NVIDIA.

---

## Questão 11 — TensorRT e otimização de inferência (difícil)

**Pergunta:** Uma equipe precisa reduzir a latência de inferência de um LLM em produção (mesmo modelo, mesmos requisitos funcionais). Qual ferramenta/estratégia da stack NVIDIA é a mais indicada?

- A) Aumentar o batch sem qualquer otimização do modelo
- B) Usar TensorRT-LLM (ou TensorRT) para otimizar o modelo — fusão de kernels, quantização (ex.: INT8/NVFP4) e planejamento de execução otimizado por GPU
- C) Re-treinar o modelo do zero em cada deploy
- D) Servir o modelo como um único script Python sem compilação

**Resposta:** B — **TensorRT/TensorRT-LLM** compila o modelo em planos otimizados para a GPU alvo: **funde kernels**, aplica **quantização** (INT8/FP8/NVFP4) e otimiza o grafo de execução, reduzindo latência e custo sem mudar os resultados. TensorRT-LLM é o padrão de inferência otimizada cobrado na NCP-GENL (deploy com NIM).

---

## Questão 12 — NeMo, NIM e o fluxo de LLM em produção (difícil)

**Pergunta:** Em 2026, o pipeline de produção de LLM da NVIDIA (de preparação de dados ao deploy) é ancorado em qual stack?

- A) Apenas Python puro e Pandas, sem ferramentas NVIDIA
- B) NeMo Curator (preparação de dados) + NeMo Customizer/Framework (fine-tuning) + NeMo Guardrails (segurança) + NIM microservices (deploy de inferência sobre TensorRT-LLM/Triton)
- C) Apache Hadoop como orquestrador de treinamento
- D) Fine-tuning manual via planilhas, sem código

**Resposta:** B — O ecossistema 2026 usa **NeMo Curator** (dados), **NeMo Customizer/Framework** (treino e fine-tuning, PEFT/LoRA), **NeMo Guardrails** (IA responsável) e **NIM** (microserviços de inferência otimizados com TensorRT-LLM/Triton). Essa stack é o objeto central das questões de deploy/otimização da NCP-GENL e NCP-AAI.

---

## Questão 13 — DLTP/NVAITC e DLAssociate: histórico (médio)

**Pergunta:** Sobre o antigo programa NVIDIA-Certified Associate: Deep Learning (DLAssociate), via DLTP/NVAITC, e o programa atual, qual afirmação está correta?

- A) O DLAssociate continua sendo a certificação comercial principal da NVIDIA em 2026
- B) O DLAssociate era uma credencial acadêmica histórica (via NVIDIA Deep Learning Training Partners / NVAITC, oferecida por universidades, frequentemente sem custo para estudantes); em 2026 o catálogo comercial da NVIDIA é o NCA/NCP, com o DLAssociate descontinuado em favor dessas provas
- C) O DLAssociate substituiu todas as certificações NCP em 2026
- D) DLAssociate é uma certificação de nuvem da Microsoft

**Resposta:** B — O **DLAssociate** foi uma credencial do programa acadêmico **DLTP/NVAITC** (validada por professores parceiros, tipicamente gratuita para estudantes), **descontinuado** em favor do portfólio comercial atual (**NCA/NCP**, lançado/expandido a partir de 2024–2026). Não há exame DLAssociate no catálogo oficial vigente de 2026.

---

## Questão 14 — NVIDIA vs certificações de nuvem (difícil)

**Pergunta:** Um time de dados/IA já possui certificações de nuvem (AWS/Azure/GCP) e quer validar proficiência técnica em LLMs e otimização de GPU. Como a certificação NVIDIA se posiciona?

- A) Substitui as certificações de nuvem — quem é NVIDIA Certified não precisa de AWS/Azure/GCP
- B) É incompatível: modelos NVIDIA só rodam em DGX on-premise, nunca em nuvens públicas
- C) Complementa: toda nuvem usa GPUs NVIDIA (EC2 p4/g5, Azure ND, GCP A3/A2); a certificação NVIDIA valida a camada de hardware/modelo (CUDA, TensorRT, RAPIDS, NeMo) que as certs de nuvem não cobrem em profundidade — mas não cobre infra de nuvem (IAM, rede, serviços gerenciados)
- D) A certificação NVIDIA cobre nuvem, substituindo a AIF-C01

**Resposta:** C — As GPUs NVIDIA estão **dentro de todas as nuvens públicas**, então a certificação NVIDIA é a camada de **"hardware/modelo"** sobre a nuvem: valida otimização e desenvolvimento em GPU (CUDA, TensorRT, RAPIDS, NeMo/NIM) com profundidade que as certs de nuvem só arranham. Não substitui cloud (que cobre IAM, rede, MLOps gerenciado) — ordem recomendada: DLI/NCA-GENL para o fundamento LLM técnico (US$ 125, não amarrado a cloud) + cloud se o alvo for vaga de nuvem.

---

*Fonte: nvidia.com/en-us/learn/certification/ (catálogo, formatos, políticas e validade, jul/2026), blueprints oficiais NCA-GENL/NCP-GENL/NCP-AAI/NCP-AII, learn.nvidia.com (DLI — cursos gratuitos e stack NeMo/NIM/TensorRT), docs.nvidia.com (TensorRT-LLM, NeMo, NIM, Triton), guias da comunidade (CertificationPractice, Preporato, examcert.app). Verifique sempre o blueprint oficial antes de agendar.*

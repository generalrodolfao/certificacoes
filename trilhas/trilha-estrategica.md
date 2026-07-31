# Trilha Estratégica de Certificações — Dados & Inteligência Artificial (2026)

> Foco em IA, com dados como alicerce. Roadmap de 12 meses, genérico e multi-cloud,
> baseado no cenário de certificações de 2026 (AWS, Microsoft Azure, Google Cloud e NVIDIA).

---

## 1. Objetivo e Público-Alvo

Esta trilha é um **roteiro genérico de 12 meses** para construir uma base sólida em nuvem,
dados e inteligência artificial e terminar com **3 certificações**, um portfólio prático
e um caminho claro de especialização em IA. Ela é para:

| Perfil | Situação | Objetivo |
|---|---|---|
| **Migrando para Dados/IA** | Profissional de outra área (negócios, suporte, dev tradicional) | Entrar no mercado de dados/IA com credibilidade |
| **Já atua em TI/Dados** | Analista, dev, DBA, infra com experiência | Formalizar conhecimento e migrar para IA/ML |
| **Quer focar em IA** | Sem ou com pouca experiência técnica | Posicionar-se nas áreas mais quentes (GenAI, agentes) |

**Resultado esperado ao final dos 12 meses:**

- [x] 1 certificação **foundational de nuvem**
- [x] 1 certificação **foundational de IA**
- [x] 1 certificação **associate/professional de IA ou dados** na cloud escolhida
- [x] 1–2 projetos de IA generativa/agentes publicados no GitHub
- [x] Rotina de renovação de certificados estruturada

---

## 2. Decisão Estratégica: IA > Dados

A trilha prioriza IA **não porque dados perderam valor, mas porque dados são o combustível
da IA** — e hoje o mercado paga e contrata mais por quem aplica dados para construir IA.

### Por que IA primeiro (dados de mercado)

- **Brasil:** a demanda por vagas que exigem competências em IA cresceu **30,3%** no último
  ano (PwC), contra 7,5% da média global; o número de vagas saltou de **19 mil (2021) para
  73 mil (2024)** — alta de ~**284%** em três anos.
- **Salários:** funções que exigem IA crescem em ritmo **2x mais rápido** que as demais, com
  bônus médio de **56%** (PwC, 2025). No Brasil, cargos ligados a IA estão em "pleno emprego",
  com desemprego técnico abaixo de 4% entre profissionais com ensino superior (INTOO/Gi Group).
- **Certificação como filtro:** vagas de IA listam certificações nomeadas como preferenciais ou
  obrigatórias, e profissionais certificados em IA comandam **premium salarial de 15% a 30%**.
- **Tendência 2026:** a área que mais cresce dentro de IA é a **IA generativa e agentes** (RAG,
  LLMs, agentes autônomos, MCP). É onde as certificações novas estão surgindo mais rápido.

### Por que dados continuam sendo a base

Sem dados limpos, versionados e acessíveis não existe modelo em produção. SQL, Python,
estatística e pipelines são **pré-requisitos implícitos de todas as certificações de IA**:

> "Certificações não substituem SQL e Python. Elas validam conhecimento de plataforma **em cima**
> desses fundamentos." — consenso entre guias de certificação 2026.

**Lógica da trilha:** aprender dados o suficiente para sustentar IA → certificar IA onde o
mercado está crescendo → aplicar em projetos de GenAI/agentes no portfólio.

---

## 3. Roadmap de 12 Meses em 5 Fases

Cadência recomendada: **10–15h/semana**. Cada fase termina com um entregável verificável
(prova aprovada, projeto publicado ou lição concluída).

### Fase 1 — Fundamentos de Nuvem (Meses 1–2)

Escolha **uma** cloud e domine o básico de serviços, preço, segurança e modelos de IA dela.
Nomes oficiais dos certificados em inglês:

| Cloud | Certificação foundational | Custo | Observação |
|---|---|---|---|
| AWS | AWS Certified Cloud Practitioner (CLF-C02) | US$ 100 | Validade 3 anos |
| Azure | Microsoft Certified: Azure Fundamentals (AZ-900) | US$ 99 | Fundamentos não expiram |
| GCP | Google Cloud Digital Leader (CDL) | US$ 99 | Sem codificação |

**Checklist da Fase 1:**

- [ ] Criar conta gratuita (free tier) na cloud escolhida
- [ ] Concluir o learning path oficial de fundamentos (AWS Skill Builder, Microsoft Learn, Google Cloud Skills Boost)
- [ ] Fazer 2–3 simulados oficiais até bater 80%+ de acertos
- [ ] Agendar e passar na certificação foundational

### Fase 2 — Fundamentos de Dados e IA (Meses 3–5)

Base técnica que sustenta tudo: SQL, Python, estatística e ML básico + primeira certificação
foundational de IA.

**Conteúdo mínimo obrigatório:**

| Tema | O que dominar | Ferramentas |
|---|---|---|
| SQL | Joins, agregações, subqueries, window functions | PostgreSQL, BigQuery, DuckDB |
| Python | Estruturas, funções, pandas, matplotlib | Jupyter |
| Estatística | Descritiva, probabilidade, correlação, regressão | Python |
| ML básico | Regressão, classificação, overfitting, métricas | scikit-learn |
| IA aplicada | O que é LLM, prompt engineering, RAG, IA responsável | —

**Certificação foundational de IA (escolha alinhada à cloud da Fase 1):**

| Cloud | Certificação | Custo | Detalhes 2026 |
|---|---|---|---|
| AWS | AWS Certified AI Practitioner (AIF-C01) | US$ 100 | 65 questões, 90 min; fundações de modelos e Bedrock/RAG pesam 28% |
| Azure | Microsoft Certified: Azure AI Fundamentals (exame **AI-901**, sucessor do AI-900) | US$ 99 | 45 min; exige noções básicas de Python; Microsoft Foundry pesa ~55–60% |
| GCP | Google Cloud Generative AI Leader | US$ 99 | 50–60 questões, 90 min; sem codificação, foco em GenAI e Vertex AI |
| Neutra | NVIDIA Certified Associate: Generative AI and LLMs (NCA-GENL) | US$ 125 | Mais técnica; transformadores, RAG, LoRA, LangChain |

**Checklist da Fase 2:**

- [ ] Curso de SQL completo + 30 exercícios práticos
- [ ] Curso de Python para dados completo + 3 mini-projetos
- [ ] Certificação foundational de IA aprovada
- [ ] Publicar no GitHub um notebook de análise de dados com dados reais

### Fase 3 — Especialização (Meses 6–8)

Certificação **associate/professional** na cloud escolhida — o marco de maior peso no currículo.
Duas rotas possíveis:

| Rota | Foco | AWS | Azure | GCP |
|---|---|---|---|---|
| **IA (recomendada)** | ML + GenAI | AWS Certified Machine Learning Engineer – Associate (MLA-C01) | Microsoft Certified: Azure AI Engineer Associate (exame **AI-103**, sucessor do AI-102) | Google Cloud Professional Machine Learning Engineer |
| **Dados** | Pipelines, warehouses, lakehouses | AWS Certified Data Engineer – Associate (DEA-C01) | Microsoft Certified: Azure Data Engineer Associate (DP-700, via Fabric — sucessor do DP-203) | Google Cloud Professional Data Engineer |

**Notas 2026:**

- O antigo **AWS Machine Learning – Specialty** foi aposentado (mar/2026); o novo caminho é
  MLA-C01 → AWS Certified Generative AI Developer – Professional (AIP-C01).
- No Azure, **AI-900 e AI-102 foram aposentados em 30/06/2026**; os atuais são **AI-901** e **AI-103**
  (focado em apps de IA e agentes com Azure AI Foundry).
- O **Professional ML Engineer (GCP)** foi reformulado em jun/2026: Vertex AI → Gemini Enterprise
  Agent Platform, RAG e agentes. É o exame mais técnico e respeitado dos três.

**Checklist da Fase 3:**

- [ ] Estudar o exam guide oficial da certificação escolhida
- [ ] Montar 1 projeto prático completo na plataforma (ex.: pipeline de dados + modelo)
- [ ] Revisar as semanas de preparação da seção 8
- [ ] Passar no exame associate/professional

### Fase 4 — IA Generativa e Agentes (Meses 9–11)

A tendência mais quente do mercado em 2026: **RAG, LLMs, embeddings, vector databases e agentes**.
O objetivo é construir, não só conhecer.

| Certificação (opcional, mas recomendada) | Provedor | Perfil |
|---|---|---|
| AWS Certified Generative AI Developer – Professional (AIP-C01) | AWS | Bedrock, RAG, agentes, vector DBs |
| Microsoft Certified: Azure AI Engineer Associate (AI-103) | Azure | Apps de IA e agentes no Foundry |
| NVIDIA Certified: Agentic AI Professional (NCP-AAI) | NVIDIA | Arquitetura, deploy e governança de agentes |
| Claude Certified Architect – Foundations (CCAR-F) | Anthropic | Agentes e MCP, neutro de cloud |
| NVIDIA Certified Associate: Generative AI and LLMs (NCA-GENL) | NVIDIA | Se você ainda não tirou na Fase 2 |

**Projetos obrigatórios (portfolio):**

- [ ] **RAG completo:** ingerir documentos → embeddings → vector store → perguntas com contexto (usando a busca da sua cloud: Amazon OpenSearch/Bedrock, Azure AI Search, Vertex AI Search)
- [ ] **Agente com ferramentas:** um agente que usa APIs/funções para executar tarefas (framework nativo da cloud ou LangChain/LangGraph)
- [ ] **Pipeline MLOps:** treinar, registrar, implantar e monitorar um modelo na plataforma
- [ ] Publicar os 3 projetos no GitHub com README em PT-BR + arquitetura em texto

### Fase 5 — Portfólio + Renovação (Mês 12)

Fechar o ciclo: consolidar o portfólio, fazer a prospecção de vagas e organizar a renovação.

| Certificação | Validade | Renovação |
|---|---|---|
| AWS (Cloud Practitioner, AIF-C01, MLA-C01, AIP-C01) | 3 anos | Reexame ou CPEs; passar no MLA-C01 renova automaticamente o AIF-C01 |
| Azure fundamentals (AI-901) | Não expira | Nenhuma |
| Azure role-based (AI-103) | 1 ano | Avaliação online gratuita anualmente |
| Google Cloud | 2 anos | Renovação via Google Skills |
| NVIDIA (NCA-GENL, NCP-AAI) | — | Verificar política no Certiverse |

**Checklist da Fase 5:**

- [ ] LinkedIn e currículo atualizados com as 3+ certificações e links dos projetos
- [ ] Post de carreira documentando a jornada (diferencial real no Brasil)
- [ ] Calendário de renovação criado (lembretes 3–6 meses antes do vencimento)
- [ ] Definição do próximo alvo: exame profissional, especialização multi-cloud ou Databricks/Snowflake

---

## 4. Como Escolher a Cloud

Use os critérios em ordem de peso:

1. **Onde está o mercado da sua região/empresas-alvo:** procure vagas de IA/dados no seu
   estado e veja qual cloud aparece mais nos requisitos.
2. **Você/empresa já usa alguma:** se seu emprego ou stack atual usa Azure/AWS/GCP, é a escolha
   óbvia — você pratica de graça e certifica no que já vive.
3. **Afinidade técnica:** AWS = mais granularidade e mercado amplo; Azure = integração com
   Microsoft/enterprise; GCP = mais respeito técnico em ML.
4. **Tipo de empregador:** startups/cloud-native tendem a AWS; enterprise/órgãos públicos e
   empresas Microsoft tendem a Azure; empresas data-heavy tendem a GCP.

### Comparativo rápido AWS vs Azure vs GCP para IA (2026)

| Critério | AWS | Azure | GCP |
|---|---|---|---|
| Reconhecimento de mercado | Mais amplo (AIF-C01 é o mais pedido) | Dominante em enterprise/Microsoft | Mais valorizado em empresas data-heavy |
| Forte em | ML Engineer + GenAI Developer (Bedrock/SageMaker) | Apps de IA e agentes (AI Foundry) | Profundidade de ML/Vertex AI |
| Estilo de prova | Cenários, memorização de fórmulas | Labs práticos, orientada a tarefas | Raciocínio profundo e ML theory |
| Exame principal | MLA-C01 (associate) | AI-103 (associate) | Professional ML Engineer (professional) |
| Preparo típico | 8–12 semanas (associate) | 8–12 semanas (associate) | 12–20 semanas (professional) |
| Salário médio EUA (2026) | Alto | Alto | Topo da lista (~US$ 170–220k) |

> **Regra de ouro:** profundidade em UMA cloud vence conhecimento raso em três. Não estude
> certificações de clouds diferentes em paralelo.

---

## 5. Pré-Requisitos e Atalhos

### Para quem já tem experiência (atalhos)

| Se você já sabe | Pule | Vá direto para |
|---|---|---|
| Nuvem básica | Fase 1 completa | Fase 2 (foundational de IA) |
| SQL + Python + estatística | Curso de Fase 2 | Fase 3 (associate) |
| ML tradicional | Foundational de IA (AIF-C01/AI-901/GenAI Leader) | Fase 3 + Fase 4 (agentes) |
| Engenharia de dados | Fase 3 rota de dados | Fase 4 (GenAI) |
| GenAI/RAG/agentes já em produção | Fases 1–4 | Fase 5 + CCAR-F ou NCP-AAI |

**Atalho recomendado para profissionais experientes:** fundamentos de cloud apenas se for
obrigatório; invista direto em MLA-C01 / AI-103 / Professional ML Engineer e adicione uma
certificação de agentes (CCAR-F, AIP-C01 ou NCP-AAI).

### Para iniciantes (regras rígidas)

- Não pular as fases 1 e 2: elas são o diferencial que sustenta as provas seguintes.
- Mesmo que "só queira IA", fazer a certificação foundational de nuvem vale a pena: é a base
  cobrada nas provas seguintes e o item de currículo mais reconhecível.
- Aceitar que certificações **não substituem experiência**: 30% do tempo deve ser em projetos.

---

## 6. Esforço Estimado

Cadência: **10–15h/semana** (fins de semana + 1h/dia útil). Total estimado: **~520–650h** em 12 meses.

| Fase | Meses | Horas/semana | Horas totais estimadas | Entregável |
|---|---|---|---|---|
| 1. Fundamentos de nuvem | 1–2 | 8–10 | 70–90 | Certificação foundational de nuvem |
| 2. Fundamentos de dados e IA | 3–5 | 12–15 | 140–180 | Foundational de IA + notebook no GitHub |
| 3. Especialização | 6–8 | 12–15 | 140–180 | Certificação associate/professional |
| 4. IA generativa e agentes | 9–11 | 12–15 | 140–180 | 3 projetos de RAG/agentes publicados |
| 5. Portfólio + renovação | 12 | 6–8 | 30–40 | Currículo/LinkedIn + plano de renovação |
| **Total** | **12** | **10–15** | **~520–650** | **3+ certificações + portfólio** |

> Ajuste: se você já domina SQL/Python, reduza a Fase 2 pela metade. Se vem do zero total,
> considere 14–16 meses em vez de 12.

---

## 7. Recursos Genéricos

### Cursos gratuitos e oficiais

| Recurso | Uso | Cloud |
|---|---|---|
| AWS Skill Builder | Learning paths oficiais + simulados | AWS |
| Microsoft Learn | Cursos oficiais para AI-901, AI-103, DP-700, AZ-900 | Azure |
| Google Cloud Skills Boost (antigo Qwiklabs) | Labs práticos com créditos gratuitos | GCP |
| NVIDIA Deep Learning Institute (DLI) | Base para NCA-GENL / agentes | Neutro |
| Coursera/edX (IBM, Stanford, DeepLearning.AI) | Python, ML, GenAI | Neutro |

### Documentação e prática

- **Free tiers:** AWS Free Tier, Azure free account, Google Cloud free tier ($300 de crédito
  inicial) — todos com créditos para IA/ML.
- **Colab / Kaggle:** GPU gratuita para treinar modelos e datasets reais.
- **Sandboxes da cloud:** Bedrock, Azure AI Foundry, Vertex AI Studio (Model Garden + Gemini API).

### Simulados (indispensáveis)

- **Oficiais:** AWS Official Practice Exams, Microsoft Practice Assessments (gratuitos).
- **Comunidade:** practice exams de Udemy/Whizlabs/TutorialsDojo; bancos gratuitos como
  OpenExamPrep (AI-901/AIF-C01), MyExamCloud, ExamCert.
- **Métrica de aprovação:** só agende quando bater **80%+ em 2 simulados consecutivos**.

---

## 8. Estratégia de Prova

### Metodologia de preparação (6 semanas por exame)

| Semana | Atividade |
|---|---|
| 1–2 | Ler o **exam guide oficial** (pesos dos domínios) + learning path oficial |
| 3–4 | Hands-on na plataforma (labs) em paralelo com o estudo teórico |
| 5 | Simulados completos; revisar cada erro anotando o tópico |
| 6 | Reforçar os 2 domínios de maior peso; revisão das anotações; agendar a prova |

### Dicas práticas

- [ ] **Sempre ler o exam guide atual** — em 2026 os exames mudam rápido (AI-901/AI-103 novos, PMLE reformulado, AWS retireu a ML-Specialty). Confira códigos e retirements na página oficial antes de agendar.
- [ ] Estudar **por domínios e pesos**, não linearmente: foque nos 2 maiores pesos (ex.: AIF-C01, "Applications of Foundation Models" = 28%).
- [ ] Fazer **hands-on de verdade**: labs na plataforma valem mais que qualquer curso teórico.
- [ ] Simulados com **timer real** (90–120 min) para treinar ritmo.
- [ ] Anotar erros num **caderno de revisão** (1 página por tópico).
- [ ] Na véspera: descansar; no dia: revisar apenas cheat sheets/anotações.
- [ ] **Não acumular provas** — fazer no máximo 1 prova por mês.
- [ ] Lembrar: certificação **abre a porta; o portfólio é quem faz você atravessar.** Invista tanto tempo construindo quanto estudando.

---

## Resumo Executivo

1. **IA > dados**, mas dados são o alicerce — aprenda dados o suficiente para sustentar IA.
2. Escolha **uma cloud** e siga nela até o fim (AWS, Azure ou GCP).
3. 5 fases em 12 meses: nuvem → dados+IA → especialização → GenAI/agentes → portfólio.
4. 3 certificações: foundational de cloud, foundational de IA, associate/professional.
5. 10–15h/semana, ~520–650h totais.
6. O diferencial final em 2026: **projetos de RAG e agentes publicados** + calendário de renovação.

---

## Benchmarks e Comparações

### 1. Comparação entre clouds para IA (2026)

| Métrica | AWS | Azure | GCP |
|---|---|---|---|
| 1ª certificação de IA | AIF-C01 (50-70h) | AI-901 (20-30h) | Generative AI Leader (10-20h) |
| Custo trilha IA completa | ~US$ 400-650 | ~US$ 363-528 | ~US$ 398-523 |
| Esforço trilha IA completa | ~410-530h | ~175-255h | ~105-165h |
| Dificuldade das provas | Média-alta | Média | Alta (Professional) |
| Reconhecimento de mercado | Muito alto | Alto (enterprise/Microsoft) | Alto (data/ML) |
| Renovação | 3 anos | Fundamentals vitalícia; Associate 1 ano | 3 anos (renewal exam) |
| Salário médio EUA (2026) | Alto | Alto | Topo (~US$ 170-220k) |
| Melhor para | Startups, cloud-native, mercado amplo | Enterprise, Microsoft 365, órgãos públicos | Empresas data-heavy, ML profundo |

### 2. Matriz de decisão cloud

| Perfil | Cloud recomendada | Por quê |
|---|---|---|
| Iniciante que quer certificar mais rápido | GCP (Generative AI Leader, 10-20h) ou Azure (AI-901, 20-30h) | Menor esforço para a primeira conquista; gera confiança e um certificado no currículo em 2-4 semanas |
| Já usa Microsoft/enterprise/órgãos públicos | Azure | Prática de graça no trabalho, fundamentals vitalícia e renovações anuais gratuitas; menor custo total |
| Busca prestígio técnico em ML | GCP (Professional ML Engineer) | Exame mais técnico e respeitado; topo de salário médio nos EUA (~US$ 170-220k) |
| Quer o maior pool de vagas/mercado amplo | AWS | AIF-C01 é a certificação de IA mais pedida; reconhecimento mais amplo entre startups e empresas cloud-native |

### 3. Benchmark de mercado IA 2026

Ordem de demanda por competências em Dados & IA (padrão do time):

1. **IA generativa/agentes** — maior crescimento; RAG, LLMs, agentes autônomos, MCP. É onde as certificações novas surgem mais rápido e onde o mercado paga o maior premium.
2. **Engenharia de dados** — pipelines, warehouses e lakehouses; base que sustenta a IA em produção (DEA-C01, DP-700).
3. **ML/MLOps** — treinar, registrar, implantar e monitorar modelos; demanda sólida e estável (MLA-C01, PMLE).
4. **Analytics** — mais saturada e com menor premium; continua relevante, mas não é onde o crescimento de 2026 está.

> No Brasil, a demanda por competências de IA cresceu **30,3%** (PwC) contra 7,5% da média global, com vagas saltando de 19 mil (2021) para 73 mil (2024) — alta de ~284%. Certificados em IA comandam premium de 15% a 30%.

### 4. Comparação de esforço por caminho

| Caminho | Tempo total estimado | Nº de certificações | Melhor para |
|---|---|---|---|
| Trilha estratégica completa (nuvem + dados/IA + associate + GenAI) | ~520-650h (12 meses) | 3+ | Iniciantes e quem quer base completa multi-conceito |
| Atalho AWS IA (AIF-C01 + MLA-C02) | ~170-220h | 2 | Mercado amplo, cloud-native, maior pool de vagas |
| Atalho Azure IA (AI-901 + AI-103) | ~100-150h | 2 | Enterprise/Microsoft, menos tempo disponível |
| Atalho GCP IA (GenAI Leader + Professional ML Engineer) | ~90-140h | 2 | Prestígio técnico em ML, empresas data-heavy |
| Rota de dados (foundational + associate de dados) | ~200-350h | 2 | Quem prefere sustentar IA pela engenharia de dados |

### 5. Benchmark de retorno

| Cenário | Custo total estimado | Retorno médio |
|---|---|---|
| Brasil — premium salarial (certificados em IA) | US$ ~100-650 (R$ ~550-3.600) | Premium de **15% a 30%** no salário; mercado em "pleno emprego" técnico (desemprego < 4%) |
| EUA — premium salarial (certificados em IA) | US$ ~100-650 | Premium de **15% a 30%**; bônus médio em funções de IA de **56%** (PwC) |
| EUA — salário médio por cloud (2026) | — | GCP topo (~US$ 170-220k), AWS e Azure altos (~US$ 140-180k) |

> **Leitura:** o custo de uma trilha completa cabe numa certificação individual (US$ ~400-650) e o retorno se paga em semanas/meses via premium salarial ou bônus — sem considerar que free tiers e simulados oficiais gratuitos reduzem ainda mais o OPEX real de estudo.

### 6. Orçamento em reais (referência R$ 5,50/US$)

| Valor (USD) | Aproximadamente (R$) |
|---|---|
| US$ 99 (AI-901, Generative AI Leader) | R$ ~545 |
| US$ 100 (AWS AI Practitioner / Cloud Practitioner) | R$ ~550 |
| US$ 125 (NVIDIA GenAI & LLM Associate) | R$ ~690 |
| US$ 150 (AWS ML Engineer Associate) | R$ ~825 |
| US$ 165 (AI-103, AB-620, AI-300) | R$ ~910 |
| US$ 200 (Databricks GAIA/DEA, GCP Professional) | R$ ~1.100 |
| US$ 300 (AWS GenAI Developer Professional) | R$ ~1.650 |

**Com ~R$ 5.000 de orçamento (sequência sugerida):**

1. ✅ Microsoft AI-901 — R$ ~545 (fundamentos de IA, nunca expira)
2. ✅ AWS AI Practitioner (AIF-C01) — R$ ~550 (a cert de IA mais pedida)
3. ✅ Microsoft AI-103 — R$ ~910 (apps + agentes, demanda 2026)
4. ✅ Databricks GenAI Engineer Associate (GAIA) — R$ ~1.100 (RAG + dados proprietários)
5. ✅ NVIDIA GenAI & LLM Associate (NCA-GENL) — R$ ~690 (profundidade técnica em LLM)

**Total: ~R$ 3.800** — sobra para cursos preparatórios ou uma tentativa extra de prova.

**Com ~R$ 10.000:** além das acima, incluir AWS ML Engineer Associate (~R$ 825) e AWS GenAI Developer Professional (~R$ 1.650). A combinação cobre fundamentos, engenharia de IA, GenAI, LLMs e múltiplas plataformas — melhor retorno que certificar só em uma nuvem para quem atua com arquitetura de IA, LangChain, Claude, MCP e engenharia de dados.

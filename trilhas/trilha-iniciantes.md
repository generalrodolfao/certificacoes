# Trilha para Iniciantes e Migrantes — entrando em Tecnologia/IA/Dados (2026)

> Para quem está começando do zero (sem base de tecnologia) ou migrando de outra área
> (direito, administração, marketing, etc.) e quer entrar em **tecnologia / IA / dados**
> gastando o mínimo possível. Roteiro de **6 meses**, ~5–10h/semana, com foco no que é
> **GRATUITO**, **BARATO (< US$ 100)** e **ESSENCIAL** — com **SQL e Python** como base obrigatória.

---

## Índice

- [1. O ponto de partida: não precisa de faculdade nem inglês fluente](#1-o-ponto-de-partida)
- [2. Fase 1 — Alfabetização digital e lógica (GRATUITO)](#2-fase-1--alfabetização-digital-e-lógica-gratuito)
- [3. Fase 2 — Base técnica (GRATUITO): PYTHON e SQL — SEÇÃO OBRIGATÓRIA](#3-fase-2--base-técnica-gratuito-python-e-sql--seção-obrigatória)
- [4. Fase 3 — Primeira certificação (GRÁTIS ou < US$ 100)](#4-fase-3--primeira-certificação-grátis-ou--us-100)
- [5. Fase 4 — Projetos de portfólio (GRATUITO)](#5-fase-4--projetos-de-portfólio-gratuito)
- [6. Cronograma de 6 meses](#6-cronograma-de-6-meses)
- [7. O que NÃO fazer](#7-o-que-não-fazer)
- [Benchmarks e Comparações](#benchmarks-e-comparações)

---

## 1. O ponto de partida

### Não precisa de faculdade nem de inglês fluente

- **Faculdade:** não é pré-requisito. O mercado de dados/IA contrata por **capacidade
  demonstrada** (projetos + certificações + portfólio), não por diploma. Muitos analistas,
  desenvolvedores e cientistas de dados entraram por curso livre + projetos no GitHub.
- **Inglês:** não é bloqueio para começar. Há ótimos cursos em **português** (Curso em Vídeo,
  por exemplo). Inglês **ajuda** (documentação e a maioria dos recursos), mas não é condição
  para os primeiros 6 meses — dá para aprender as duas coisas em paralelo.
- **Idade / área de origem:** irrelevantes. Migrantes de direito, administração e marketing
  têm vantagem real: **entendem o negócio**, e o trabalho de dados/IA é exatamente traduzir
  negócio em dados. Sua experiência anterior é ativo, não atraso.

### O que você PRECISA de verdade

| Pré-requisito | Por quê | Custo |
|---|---|---|
| **Lógica e curiosidade** | Mais importante que qualquer ferramenta; é a capacidade de quebrar um problema em passos | R$ 0 |
| **5–10h/semana** | Constância vence intensidade. 30 min/dia batem 6h num domingo | R$ 0 |
| **Um computador (qualquer um)** | PC ou notebook simples basta; quase tudo roda no navegador (Colab, SQLBolt, freeCodeCamp) | Se você não tem, é o único "investimento" real |
| **Conta Google gratuita** | Acessa Colab, Kaggle, BigQuery sandbox, Google AI Essentials | R$ 0 |
| **Conta GitHub gratuita** | Onde seu portfólio vai morar | R$ 0 |

> **Regra do realismo:** em 6 meses você não sai como sênior. Você sai **empregável de
> entrada** (estágio/júnior/trainee) e com base para seguir para a trilha estratégica de
> certificações. Não prometemos milagre — prometemos um caminho que funciona.

---

## 2. Fase 1 — Alfabetização digital e lógica (GRATUITO)

**Objetivo:** entender o básico de como a tecnologia, a nuvem e a IA funcionam antes de
escrever a primeira linha de código. É a fase que evita você se sentir perdido depois.

**Tempo estimado: 3–4 semanas** (cerca de 30–40h).

| Etapa | O que fazer | Recurso (grátis) | Tempo |
|---|---|---|---|
| **Lógica de programação** | Aprenda a pensar em passos, fluxos e algoritmos — o alicerce de qualquer linguagem | **Curso em Vídeo — Algoritmos** (Gustavo Guanabara, PT-BR) em cursoemvideo.com ou YouTube | ~40h |
| **O que é computação em nuvem (conceito)** | Entender o que é cloud (dados e IA rodam em nuvem) sem virar especialista | **AWS Cloud Practitioner Essentials** no [AWS Skill Builder](https://skillbuilder.aws) (grátis, com legenda) ou vídeos PT-BR no YouTube | ~6–8h |
| **O que é IA e dados (conceito)** | Vocabulário básico: IA generativa, LLM, prompt, dado estruturado vs. não estruturado | **Google Cloud — "Introduction to Generative AI"** (badge gratuito, ~45min) via Cloud Skills Boost; **IBM SkillsBuild — AI Fundamentals** (grátis, ~10h, badge Credly) | ~5–10h |
| **Google AI Essentials (audit gratuito)** | Curso oficial do Google sobre IA generativa para não-técnicos; audit do conteúdo no Coursera é grátis (certificado é pago) | **Google AI Essentials** em grow.google/ai-essentials (audit no Coursera) | ~5–10h |

**Entregável da Fase 1:** você consegue explicar em 3 frases o que é IA generativa, o que é
uma LLM e o que é nuvem — e já tem **1–2 badges gratuitos** no LinkedIn (Google Cloud
Introduction to Generative AI + IBM SkillsBuild).

> Dica: ainda nesta fase, abra sua conta gratuita no **GitHub** e no **Kaggle**. Vai usar já
> na Fase 2.

---

## 3. Fase 2 — Base técnica (GRATUITO): PYTHON e SQL — SEÇÃO OBRIGATÓRIA

### Por que Python e SQL são o mínimo para IA/dados

Esta é a única seção não-negociável da trilha. Motivos:

1. **SQL é a língua dos dados.** Toda empresa guarda dados em bancos relacionais. Qualquer
   vaga de dados/IA — analista, engenheiro de dados, até cientista — cobra SQL em entrevista.
   Não existe IA aplicada sem dados, e os dados vivem em bancos que respondem a SQL.
2. **Python é a língua da IA.** É onde se faz análise (pandas), modelos de ML (scikit-learn)
   e integrações com IA generativa (APIs de LLMs). Todas as certificações de IA assumem
   noções básicas de Python (a própria Microsoft diz isso sobre o AI-901).
3. **São a dupla que multiplica tudo o resto.** Certificações de nuvem (AWS, Azure, GCP)
   e de IA **validam plataforma em cima** desses fundamentos — não os substituem. Quem pula
   SQL/Python compra certificado e não consegue aplicar nada.
4. **São gratuitas para aprender e eternamente úteis.** Você pode começar hoje, sem pagar nada,
   e o conhecimento não expira como uma certificação.

> **Regra de ouro da trilha:** primeiro SQL + Python funcionando em projetos, depois a
> certificação. Nessa ordem. Pular a base é a causa nº1 de gente que paga certificação
> e não consegue a primeira vaga.

---

### Trilha de PYTHON gratuita (na ordem certa)

Estude **uma** destas rotas de A a Z — misturar 3 cursos ao mesmo tempo é o erro clássico.
Ordem recomendada dos tópicos: **sintaxe → listas/dicionários → funções → loops → pandas/numpy**.

**Rota A (em português, recomendada para quem fica mais confortável em PT-BR):**
1. **Curso em Vídeo — Python 3, Mundos 1→2→3** (Gustavo Guanabara, grátis, ~120h no total).
   Mundo 1 = sintaxe e lógica; Mundo 2 = condições, loops, funções; Mundo 3 = listas,
   tuplas, dicionários, módulos e erros. É o melhor "português" gratuito que existe.
2. Depois, bibliotecas de dados: **freeCodeCamp — Data Analysis with Python** (pandas, numpy,
   matplotlib, grátis, com certificado) ou **Kaggle Learn — Pandas** (grátis, ~4h).

**Rota B (em inglês, com certificados gratuitos de peso):**
1. **freeCodeCamp — Scientific Computing with Python** (grátis, ~40h, certificado grátis,
   roda no navegador) — sintaxe, estruturas de dados, funções, OOP.
2. **freeCodeCamp — Data Analysis with Python** (grátis, ~40h, certificado grátis) — numpy,
   pandas, matplotlib, seaborn, com 5 projetos. **Este é o melhor custo-benefício zero.**
3. Alternativa rápida: **CS50P (Harvard)** — grátis, ~36h, certificado gratuito, rigoroso.

**Checklist de Python para marcar como "dominei":**
- [ ] Variáveis, tipos, input/output
- [ ] Condicionais (`if/elif/else`)
- [ ] Listas e dicionários (essenciais para dados)
- [ ] Loops (`for`, `while`)
- [ ] Funções
- [ ] Leitura de arquivos CSV/Excel
- [ ] **pandas** (carregar, filtrar, agrupar) e **numpy** (cálculos)
- [ ] Gráficos simples com matplotlib

---

### Trilha de SQL gratuita (na ordem certa)

Ordem recomendada dos tópicos: **SELECT/WHERE → JOINs → GROUP BY/agregações → subqueries → CTEs**.

| Passo | Recurso (grátis) | O que você aprende |
|---|---|---|
| 1. SELECT, WHERE, filtros, ORDER BY | **[SQLBolt](https://sqlbolt.com)** (interativo, no navegador, ~4–8h) ou **Khan Academy — Intro to SQL** (grátis, ~8h) | A base de qualquer consulta |
| 2. JOINs (INNER, LEFT/RIGHT) | **SQLBolt (lições 6–7)** + **W3Schools SQL** (referência) | Juntar tabelas — o conceito que separa quem sabe de quem copia |
| 3. GROUP BY e agregações (COUNT, SUM, AVG) | **SQLBolt (lições 8–9)** + **SQLZoo** (exercícios grátis) | Resumir dados: vendas por mês, média por categoria etc. |
| 4. Subqueries | **SQLZoo** + **Mode SQL Tutorial** (grátis) | Consultas dentro de consultas |
| 5. CTEs (`WITH`) | **Mode SQL Tutorial** + **Kaggle Learn — SQL** (grátis, certificado) | Organizar consultas complexas, padrão usado no dia a dia profissional |
| 6. Prática em banco real | **BigQuery sandbox** (grátis, sem cartão de crédito) com datasets públicos | SQL em escala real de nuvem |

> Se preferir em português: **Curso em Vídeo — MySQL** (Gustavo Guanabara, grátis) cobre
> os fundamentos. Use como apoio à rota acima, não como substituto da prática em banco.

**Checklist de SQL para marcar como "dominei":**
- [ ] `SELECT` com filtros (`WHERE`, `BETWEEN`, `LIKE`, `IN`)
- [ ] `JOIN` (`INNER` e `LEFT`) entre 2+ tabelas
- [ ] `GROUP BY` com `COUNT`/`SUM`/`AVG`
- [ ] `HAVING` vs `WHERE`
- [ ] Subqueries
- [ ] CTEs (`WITH`)
- [ ] Rodar consultas de verdade no BigQuery sandbox

---

### Tabela-resumo: tópico | recurso gratuito | tempo | o que você aprende

| Tópico | Recurso gratuito (link direto) | Tempo estimado | O que você aprende |
|---|---|---|---|
| Lógica de programação | [Curso em Vídeo — Algoritmos](https://www.cursoemvideo.com) | ~40h | Pensar em passos e fluxos, base universal |
| Python — sintaxe | [Curso em Vídeo — Python Mundo 1](https://www.cursoemvideo.com/curso/python-3-mundo-1/) ou [freeCodeCamp Scientific Computing](https://www.freecodecamp.org/learn/scientific-computing-with-python/) | ~40h | Variáveis, tipos, condicionais, input/output |
| Python — listas/dicionários | [Curso em Vídeo — Python Mundo 3](https://www.cursoemvideo.com/curso/python-3-mundo-3/) | ~40h | Estruturas de dados — o coração de qualquer análise |
| Python — funções e loops | Curso em Vídeo Mundos 2–3 / freeCodeCamp | ~30h | Reuso de código e repetição controlada |
| Python — pandas/numpy | [freeCodeCamp — Data Analysis with Python](https://www.freecodecamp.org/learn/data-analysis-with-python/) ou [Kaggle Learn — Pandas](https://www.kaggle.com/learn/pandas) | ~40h | Manipular tabelas de dados como um profissional |
| SQL — SELECT/WHERE | [SQLBolt](https://sqlbolt.com) ou [Khan Academy — SQL](https://www.khanacademy.org/computing/computer-programming/sql) | ~8h | Consultas básicas |
| SQL — JOINs | SQLBolt (lições 6–7) + [W3Schools](https://www.w3schools.com/sql/) | ~6h | Combinar tabelas |
| SQL — GROUP BY/agregações | SQLBolt (8–9) + [SQLZoo](https://sqlzoo.net) | ~6h | Resumos e totais |
| SQL — subqueries e CTEs | [Mode SQL Tutorial](https://mode.com/sql-tutorial/) + [Kaggle Learn — SQL](https://www.kaggle.com/learn/advanced-sql) | ~10h | Consultas profissionais |
| SQL em banco real | [BigQuery sandbox](https://cloud.google.com/bigquery/docs/sandbox) (sem cartão) | contínuo | SQL em nuvem, escala real |

---

### Exercício final recomendado (projetinho que une tudo)

**"Consultar em SQL + analisar em Python"** — faça este projeto uma vez com um dataset público
e você sai da Fase 2 com o portfólio de entrada pronto:

1. **Dados:** escolha um dataset público no **Kaggle** (ex.: vendas, filmes, imobiliário)
   ou um **dataset público do BigQuery** (ex.: dados de voos, CAGED, crédito).
2. **Parte SQL (no BigQuery sandbox):** carregue/consulte o dataset e responda a perguntas
   como "quantas vendas por mês?", "top 10 produtos por receita?", "média por categoria".
   Use `JOIN`, `GROUP BY`, e pelo menos uma CTE.
3. **Parte Python (no Google Colab ou Kaggle):** baixe o mesmo dataset e faça a mesma análise
   com **pandas/numpy**, gerando 2–3 gráficos com matplotlib.
4. **Publique:** suba o notebook para o **GitHub** (pasta `projetos/vendas-analise`) com um
   README em português explicando o que descobriu.

**Entregável da Fase 2:** um repositório público no GitHub com a análise completa, prova
concreta de SQL + Python + pandas.

---

## 4. Fase 3 — Primeira certificação (GRÁTIS ou < US$ 100)

### As portas de entrada em 2026

Todas custam **US$ 0–100** e têm preparação oficial **gratuita**. A escolha depende do seu perfil:

| Certificação | Custo | Esforço | Grátis? | Barato? | Essencial? |
|---|---|---|---|---|---|
| **Badges gratuitos** (Databricks Lakehouse/GenAI/AI Agent Fundamentals; IBM SkillsBuild AI; Google Cloud "Intro to GenAI") | **US$ 0** | 1–15h cada | ✅ | ✅ | ⚠️ Bom primeiro passo, peso baixo no currículo |
| **Google AI Essentials** | **US$ 0 (audit)** / ~US$ 49–99 (certificado) | 5–10h | ✅ (audit) | ✅ | ⚠️ Alfabetização em IA, não-técnico; marca Google |
| **AWS Certified Cloud Practitioner (CLF-C02)** | **US$ 100** | 20–40h (learning path grátis no Skill Builder) | ⚠️ (treino grátis) | ✅ (na faixa dos US$ 100) | ✅ A mais reconhecida para nuvem; abre porta para IA da AWS |
| **Microsoft Azure AI Fundamentals (AI-901)** | **US$ 99** | 20–30h (Microsoft Learn grátis) | ⚠️ (treino grátis) | ✅ | ✅ Não expira; exige noções de Python (você já terá) |
| **Google Cloud Generative AI Leader** | **US$ 99** | 10–20h (Cloud Skills Boost grátis, ~8h de curso) | ⚠️ (treino grátis) | ✅ | ✅ Sem código; pode conseguir voucher grátis em eventos "Cloud OnAir" |

### Recomendação por perfil

| Seu perfil | Primeira certificação | Por quê |
|---|---|---|
| **Migrou de negócios** (direito, admin, marketing) e quer IA aplicada | **AI-901** (US$ 99) ou **Google AI Essentials** (barato/audit) | Foco em IA, não expira, preparo grátis no Microsoft Learn, sem exigeência de código profundo — você já terá o básico de Python |
| **Quer nuvem / mercado amplo / AWS** | **AWS Cloud Practitioner** (US$ 100) | A certificação de nuvem mais pedida; treino 100% grátis no Skill Builder (900+ cursos, simulados) |
| **Quer o caminho mais rápido e mais barato** | **Badges grátis primeiro** (Databricks, IBM) → depois **Generative AI Leader** (US$ 99) | Zero risco para começar; GenAI Leader é só 10–20h e sem código — a primeira certificação real mais rápida |
| **Sem nenhum dinheiro este mês** | Só badges gratuitos + Google AI Essentials (audit) | Você constrói currículo com US$ 0 enquanto junta os US$ 99–100 |

> **Consistência entre trilhas:** se você pretende seguir depois para a trilha estratégica
> (AWS/Azure/GCP), escolha a certificação da **mesma cloud** que pretende especializar.
> Se não sabe ainda, **AI-901** é a aposta mais neutra e barata, e **Cloud Practitioner** a
> mais reconhecida. Não faça as duas — faça uma.

### Checklist da Fase 3

- [ ] Concluir a base de Python/SQL (Fase 2) antes de pagar a prova
- [ ] Fazer o learning path **oficial e gratuito** (Skill Builder / Microsoft Learn / Skills Boost)
- [ ] Bater **80%+ em 2 simulados** antes de agendar (há simulados gratuitos oficiais)
- [ ] Agendar e passar na certificação escolhida
- [ ] Postar o badge/certificado no LinkedIn

---

## 5. Fase 4 — Projetos de portfólio (GRATUITO)

Certificação **abre a porta; o portfólio é quem faz você atravessar.** Tudo abaixo custa US$ 0.

| Onde praticar | O que dá | Limites gratuitos (2026) |
|---|---|---|
| **Kaggle** | Notebooks, datasets reais, competições; prático para SQL e Python | 30h/semana de GPU grátis, datasets ilimitados |
| **Google Colab** | Jupyter no navegador, ótimo para pandas/análises | Grátis (GPU com limites) |
| **BigQuery sandbox** | SQL em escala real de nuvem, datasets públicos | Sem cartão de crédito; 1TB de consulta/mês, 10GB de armazenamento |
| **GitHub** | Onde o portfólio mora (repositórios + README) | Repositórios públicos ilimitados |
| **AWS Free Tier** | Praticar nuvem de verdade (S3, EC2) | 12 meses de uso gratuito (exige cartão, mas sem cobrança dentro dos limites) |
| **Azure free account** | Praticar Azure (AI Foundry, serviços de IA) | US$ 200 de crédito por 30 dias + serviços grátis 12 meses |
| **Google Cloud free tier** | Praticar GCP (Vertex AI, BigQuery) | US$ 300 de crédito inicial |
| **Databricks Community Edition** | Lakehouse básico, SQL e notebooks | Gratuito para aprendizado |

**Três projetos recomendados (cada um 1–2 semanas, todos publicados no GitHub):**

1. **Análise de dados com SQL + Python** — o projeto da Fase 2, já publicado.
2. **Dashboard simples** — use **Looker Studio** (grátis) conectado ao BigQuery sandbox para
   visualizar o mesmo dataset. Agrega "comunicação de resultado".
3. **Primeiro contato com IA generativa** — use uma API gratuita de LLM (ex.: Gemini API free
   tier) num notebook do Colab para resumir um texto ou responder perguntas sobre seus dados
   (mini-RAG). É o seu cartão de visita para a área que mais cresce em 2026.

---

## 6. Cronograma de 6 meses

Cadência: **5–10h/semana** (1h/dia em dias úteis + 2–4h no fim de semana). Total estimado:
**~180–260h**. Ajuste o mês 6 se precisar de mais tempo — constância importa mais que prazo.

| Mês | Fase | O que fazer | Entregável |
|---|---|---|---|
| 1 | 1. Alfabetização e lógica | Algoritmos (Curso em Vídeo) + conceitos de nuvem/IA + contas (GitHub, Kaggle, Google) | Badges grátis (Google Intro to GenAI, IBM SkillsBuild) + contas criadas |
| 2 | 2. Base técnica | Python: sintaxe → listas → funções (Curso em Vídeo ou freeCodeCamp) | 30+ exercícios resolvidos no GitHub |
| 3 | 2. Base técnica | SQL: SELECT/WHERE → JOINs → GROUP BY (SQLBolt + Khan + SQLZoo) | SQLBolt concluído + consultas no BigQuery sandbox |
| 4 | 2. Base técnica | Python de dados (pandas/numpy via freeCodeCamp) + SQL avançado (subqueries, CTEs) | **Projetinho SQL + Python publicado no GitHub** |
| 5 | 3. Primeira certificação | Preparação oficial grátis + simulados (80%+) | Certificação escolhida (US$ 0–100) aprovada |
| 6 | 4. Portfólio + busca | Projeto 2 (dashboard) + projeto 3 (IA generativa) + LinkedIn/currículo atualizados | 3 projetos no GitHub + LinkedIn com badges/certificação + inscrição em vagas de estágio/júnior/trainee |

> **Entregável final dos 6 meses:** 1 certificação (ou conjunto de badges, se optou por
> US$ 0), 2–3 projetos públicos no GitHub, e currículo pronto para vagas de entrada em
> dados/IA.

---

## 7. O que NÃO fazer

- ❌ **Comprar bootcamp caro (R$ 5.000–20.000) no começo.** 90% do conteúdo é gratuito
  (as trilhas acima). Só considere curso pago *depois* dos 6 meses, para tópico específico
  que você não achou de graça. Ninguém vende "o segredo" — tudo está nos links da Fase 2.
- ❌ **Fazer 5 trilhas/cursos ao mesmo tempo.** É a forma mais rápida de não terminar nenhuma.
  Uma rota de Python + uma rota de SQL, de ponta a ponta.
- ❌ **Pular SQL ou Python para "ir direto à IA".** É a armadilha nº1. Certificações de IA
  e nuvem assumem essa base; sem ela você paga e não aplica.
- ❌ **Colecionar certificados sem projeto.** Certificado sem portfólio = folha. Projeto
  publicado vale mais que 5 badges parados.
- ❌ **Pagar a prova antes de bater 80% nos simulados.** Reprovação custa a mesma taxa
  (US$ 99–100) que a aprovação — e não devolve nada.
- ❌ **Esperar "estar pronto" para publicar no LinkedIn.** Publique cada badge, cada projeto,
  cada curso concluído. No Brasil, a visibilidade conta muito para vagas de entrada.
- ❌ **Desistir no mês 3 por sentir que "não é para você".** Todo programador travou em JOIN
  e em função. O que separa quem entra é só ter continuado.

---

## Benchmarks e Comparações

### 1. Custo total da trilha (quase zero)

| Item | Custo |
|---|---|
| Cursos de lógica, Python e SQL (Fase 1–2) | **US$ 0** |
| Ferramentas de prática (Colab, Kaggle, BigQuery sandbox, GitHub) | **US$ 0** |
| Badges gratuitos (Databricks, IBM, Google Cloud) | **US$ 0** |
| Preparação oficial para a certificação (Skill Builder / Microsoft Learn / Skills Boost) | **US$ 0** |
| **Certificação final (a única despesa, opcional se quiser 100% grátis)** | **US$ 0 – 100** |
| **TOTAL** | **US$ 0 – 100 (R$ ~0 – 550)** |

> Com a exceção do exame final (e de internet/eletricidade), a trilha inteira é gratuita.
> É deliberado: o diferencial desta trilha é **custo de entrada quase zero**.

### 2. Comparação das portas de entrada

| Certificação | Custo | Esforço | Grátis/Barato/Essencial |
|---|---|---|---|
| Badges Databricks (Lakehouse, GenAI, AI Agent Fundamentals) | US$ 0 | 1–2h cada | Grátis ✅ · barato ✅ · essencial ⚠️ (vitrine) |
| IBM SkillsBuild AI Fundamentals | US$ 0 | ~10h | Grátis ✅ · barato ✅ · essencial ⚠️ |
| Google AI Essentials | US$ 0 (audit) / ~US$ 49–99 (cert) | 5–10h | Grátis (audit) ✅ · barato ✅ · essencial ⚠️ (não-técnico) |
| Microsoft Azure AI Fundamentals (**AI-901**) | **US$ 99** | 20–30h | Treino grátis ✅ · barato ✅ · **essencial ✅** (não expira, porta para IA) |
| AWS Cloud Practitioner (**CLF-C02**) | **US$ 100** | 20–40h | Treino grátis ✅ · barato ✅ · **essencial ✅** (a mais pedida em nuvem) |
| Google Cloud **Generative AI Leader** | **US$ 99** | 10–20h | Treino grátis ✅ · barato ✅ · **essencial ✅** (sem código, pode ter voucher grátis) |

**Ordem de prioridade recomendada (em geral):** badges grátis (mês 1) → 1 certificação
de US$ 99–100 (mês 5) → depois a certificação associate da mesma cloud na trilha estratégica.

### 3. Salário de entrada em dados/IA vs retorno esperado (realista)

| Função de entrada (Brasil, 2026, referencial) | Salário típico |
|---|---|
| Estágio em dados/TI | R$ 1.500 – 2.500/mês |
| Analista de dados / BI júnior | R$ 3.500 – 6.000/mês |
| Assistente de dados / dados junior (SQL + Python) | R$ 4.000 – 7.000/mês |
| Desenvolvedor Python (dados/automação) júnior | R$ 5.000 – 8.000/mês |

- **Retorno do investimento:** se a trilha custou US$ 100 (R$ ~550), ela se paga **no primeiro
  mês** de um salário de entrada — e não tem mensalidade nem recorrência. Esse é o ponto forte:
  o custo é uma vez só e pequeno.
- **Leitura realista:** em 6 meses você não pega a vaga sênior nem o salário de "cientista de
  dados". Você pega a **porta de entrada**. A partir daí, certificações associate e projetos
  seguintes (trilha estratégica) empurram o salário para cima.
- **Premium por certificação:** profissionais certificados em IA comandam premium de **15–30%**
  (referência PwC 2025) — mas isso vale para quem já está empregado; para quem entra, a
  certificação é **diferencial de entrevista**, não salário maior automático.

### 4. Demanda 2026 (onde a trilha leva você)

1. **IA generativa/agentes** — maior crescimento; é o destino final da trilha (projeto 3 da
   Fase 4) e o que mais paga. Agentes, RAG, LLMs.
2. **Engenharia de dados** — pipelines e warehouses; base que sustenta a IA em produção;
   forte demanda por gente com SQL + Python sólidos.
3. **ML/MLOps** — demanda sólida, exige mais matemática/estatística; não é a porta de entrada
   dos primeiros 6 meses.
4. **Analytics** — mais saturada, menor premium, mas a **porta de entrada mais comum** para
   quem chega com SQL + Python + dashboard.

> A trilha de 6 meses te coloca em **analytics/engenharia de dados de entrada**, com o
> caminho aberto para IA generativa — que é onde o mercado mais cresce em 2026.

### 5. Ponto de vista: onde a trilha iniciante vence e perde

**Onde vence:**
- **Custo zero/baixo:** US$ 0–100 no total contra bootcamps de R$ 5–20 mil.
- **Entra no mercado de IA/dados de verdade:** com SQL + Python + projetos + 1 certificação,
  você tem o pacote que vagas de entrada exigem.
- **Sem risco financeiro:** se abandonar no mês 2, não perdeu dinheiro — perdeu só tempo.
- **Base reutilizável:** SQL/Python não expiram e servem para qualquer trilha futura
  (AWS, Azure, GCP, Databricks, ML).

**Onde perde (seja honesto consigo):**
- **Não substitui experiência:** nenhuma certificação o faz. Os primeiros 6 meses produzem
  candidatura forte para júnior/estágio, não garantia de vaga.
- **Precisará de projetos para valer:** sem o GitHub recheado, o certificado pesa pouco.
  A trilha força projetos por isso.
- **Não dá o salário sênior:** retorno de entrada é porta de entrada. O crescimento vem dos
  12–24 meses seguintes (trilha estratégica + experiência real).
- **Custo do exame pode ser barreira local:** se US$ 99–100 é inviável, a rota 100% grátis
  (badges + audit do Google AI Essentials) ainda existe — só é menos forte no currículo.

---

## Resumo Executivo

1. **Não precisa** de faculdade nem inglês fluente para começar — precisa de lógica,
   curiosidade e 5–10h/semana.
2. Fase 1 (1 mês): lógica + conceitos de nuvem/IA — **tudo grátis** (Curso em Vídeo, IBM,
   Google Cloud).
3. Fase 2 (3 meses): **Python + SQL — obrigatório** — gratuito (Curso em Vídeo/freeCodeCamp
   + SQLBolt/Khan/SQLZoo/BigQuery sandbox) + projetinho final no GitHub.
4. Fase 3 (1 mês): primeira certificação **US$ 0–100** — recomenda-se **AI-901** (US$ 99,
   não expira) para a maioria, **Cloud Practitioner** (US$ 100) se quer nuvem/AWS, badges
   grátis se quer gastar zero.
5. Fase 4 (1 mês): 3 projetos gratuitos (Kaggle, Colab, BigQuery, GitHub) + busca de vaga.
6. **Custo total: US$ 0–100.** Retorno: primeira vaga de entrada em dados/IA + base sólida
   para a trilha estratégica.

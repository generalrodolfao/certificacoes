# SQL vs Python na jornada Dados/IA (2026)

**Quando usar cada um, o mínimo que precisa de cada, e a ordem de aprendizado**  
Julho 2026 · Alinhado à trilha-iniciantes.md do repositório

---

## 1. A resposta curta

> **SQL é a língua dos dados; Python é a língua da IA.** Não é um contra o outro — é uma
> **dupla obrigatória** na jornada dados/IA. SQL responde "o que aconteceu" direto do banco;
> Python responde "o que vai acontecer / como automatizar" com modelos e integrações.

A regra de ouro da trilha-iniciantes: **primeiro SQL + Python funcionando em projetos, depois
a certificação.** Pular a base é a causa nº1 de quem paga certificação e não consegue a
primeira vaga.

---

## 2. Comparativo por tarefa

| Tarefa | Ferramenta certa | Por quê |
|--------|------------------|---------|
| **Consulta e agregação** (quantas vendas por mês, top 10) | **SQL** 🥇 | O banco já faz isso nativamente; mais rápido, sem mover dados |
| **Análise exploratória** (estatística, correlações, transformações) | **Python (pandas/numpy)** 🥇 | Bibliotecas ricas; pandas lida com shape messy e tipos complexos |
| **ETL simples** (extract + transform leve) | **SQL** ✅ | Views, CTEs e `MERGE`/`INSERT` cobrem boa parte do pipeline |
| **ETL complexo** (múltiplas fontes, limpeza pesada, scripts) | **Python** 🥇 | Controle de programação, orquestração, bibliotecas de ingestão |
| **Machine Learning** (treinar/avaliar modelo) | **Python** 🥇 (scikit-learn, XGBoost) | Não existe ML sério em SQL; Python é o padrão |
| **GenAI / integração com LLM** (chamar API, RAG, embeddings) | **Python** 🥇 | Todas as SDKs de LLM (OpenAI, Anthropic, Google) são Python-first |
| **Responder perguntas de negócio ad-hoc** | **SQL** ✅ | Pergunta simples → consulta simples, resposta em segundos |
| **Dashboard/BI** (Looker, Power BI, Metabase) | **SQL** ✅ | Quase todo BI consome dados via consulta SQL |

### A fronteira prática

| Situação | Use |
|----------|-----|
| Os dados estão **num banco relacional** e a pergunta cabe num `SELECT` | **SQL** — não mova 10 GB pra Python se o banco responde em 1 linha |
| A pergunta exige **loop, função, biblioteca, modelo ou API** | **Python** |
| Dados **sujos/messy** (JSON aninhado, texto, CSV irregular) | **Python** (pandas) |
| Volume **enorme** agregado no servidor | **SQL** (a agregação acontece no banco, você recebe o resumo) |
| Dados em **parquet/s3/arquivos**, não em banco | **Python** (ou SQL num lakehouse tipo BigQuery/Databricks) |
| Pipeline que roda **todo dia sozinho** | **Python** (orquestração/scripts) — SQL é o passo dentro do script |

> **Regra de bolso:** se der para responder com agregação no banco, SQL vence. Se precisar de
> lógica de programação, modelo ou integração, Python vence. Profissionais usam **os dois na
> mesma tarefa**: SQL extrai/prepara, Python analisa/modela.

---

## 3. O mínimo que você precisa de cada

### SQL — mínimo para dados/IA (na ordem certa)

1. `SELECT` com filtros (`WHERE`, `BETWEEN`, `LIKE`, `IN`, `ORDER BY`)
2. `JOIN` (`INNER` e `LEFT`) entre 2+ tabelas — **o conceito que separa quem sabe de quem copia**
3. `GROUP BY` com agregações (`COUNT`, `SUM`, `AVG`) e `HAVING` vs `WHERE`
4. Subqueries
5. **CTEs** (`WITH`) — padrão usado no dia a dia profissional

Checklist da trilha-iniciantes:
- [ ] `SELECT` com filtros (`WHERE`, `BETWEEN`, `LIKE`, `IN`)
- [ ] `JOIN` (`INNER` e `LEFT`) entre 2+ tabelas
- [ ] `GROUP BY` com `COUNT`/`SUM`/`AVG`
- [ ] `HAVING` vs `WHERE`
- [ ] Subqueries
- [ ] CTEs (`WITH`)
- [ ] Rodar consultas de verdade no BigQuery sandbox

### Python — mínimo para dados/IA (na ordem certa)

1. Sintaxe: variáveis, tipos, `input`/`output`
2. Condicionais (`if/elif/else`)
3. Listas e dicionários (**essenciais para dados**)
4. Loops (`for`, `while`)
5. Funções
6. Leitura de arquivos CSV/Excel
7. **pandas** (carregar, filtrar, agrupar) e **numpy** (cálculos)
8. Gráficos simples com matplotlib

Checklist da trilha-iniciantes:
- [ ] Variáveis, tipos, input/output
- [ ] Condicionais (`if/elif/else`)
- [ ] Listas e dicionários
- [ ] Loops (`for`, `while`)
- [ ] Funções
- [ ] Leitura de arquivos CSV/Excel
- [ ] **pandas** e **numpy**
- [ ] Gráficos simples com matplotlib

---

## 4. Recursos gratuitos (2026)

| Tópico | Recurso gratuito (link direto) | Tempo |
|--------|-------------------------------|-------|
| Lógica de programação | [Curso em Vídeo — Algoritmos](https://www.cursoemvideo.com) | ~40h |
| Python — sintaxe | [Curso em Vídeo — Python Mundo 1](https://www.cursoemvideo.com/curso/python-3-mundo-1/) ou [freeCodeCamp Scientific Computing](https://www.freecodecamp.org/learn/scientific-computing-with-python/) | ~40h |
| Python — listas/dicionários | [Curso em Vídeo — Python Mundo 3](https://www.cursoemvideo.com/curso/python-3-mundo-3/) | ~40h |
| Python — pandas/numpy | [freeCodeCamp — Data Analysis with Python](https://www.freecodecamp.org/learn/data-analysis-with-python/) ou [Kaggle Learn — Pandas](https://www.kaggle.com/learn/pandas) | ~40h |
| SQL — SELECT/WHERE | [SQLBolt](https://sqlbolt.com) ou [Khan Academy — SQL](https://www.khanacademy.org/computing/computer-programming/sql) | ~8h |
| SQL — JOINs | SQLBolt (lições 6–7) + [W3Schools](https://www.w3schools.com/sql/) | ~6h |
| SQL — GROUP BY/agregações | SQLBolt (8–9) + [SQLZoo](https://sqlzoo.net) | ~6h |
| SQL — subqueries e CTEs | [Mode SQL Tutorial](https://mode.com/sql-tutorial/) + [Kaggle Learn — SQL](https://www.kaggle.com/learn/advanced-sql) | ~10h |
| SQL em banco real | [BigQuery sandbox](https://cloud.google.com/bigquery/docs/sandbox) (sem cartão) | contínuo |

> Todo esse material é gratuito. A trilha-iniciantes recomenda **uma** rota de Python e **uma**
> rota de SQL, de ponta a ponta — misturar 3 cursos ao mesmo tempo é o erro clássico.

---

## 5. Ordem de aprendizado: SQL primeiro, Python depois, ou juntos?

Há duas escolas — e a resposta depende do seu objetivo.

### Opção A: SQL primeiro (4–6 semanas), Python depois

| Argumentos a favor | Argumentos contra |
|---|---|
| **Vitória rápida:** em 2–3 semanas você já consulta um banco real — motivação alta | Atraso o início de Python, que é o pré-requisito de certificações de IA |
| É a porta de entrada mais comum para **vagas de dados** (analista/BI júnior) | Para quem quer IA (e não analytics), SQL sozinho não abre caminho |
| SQL é **mais fácil** de assimilar antes — menos conceitos simultâneos | Risco de "travar" na consulta e não avançar |
| A lógica de agregação/filtro aprendida em SQL **ajuda depois no pandas** (filtrar, groupby são análogos) | — |

### Opção B: Python primeiro, SQL depois (ou juntos)

| Argumentos a favor | Argumentos contra |
|---|---|
| **Python é o pré-requisito de facto** das certificações de IA (AI-901, NCA-GENL, GAIA) | Sem SQL, você não consegue "alimentar" o Python com dados de banco |
| A lógica de programação (variáveis, loops, funções) é a base universal | Python é mais longo até a primeira "vitória" que SQL |
| É a ordem da **trilha-iniciantes**: mês 2 Python sintaxe → mês 3 SQL → mês 4 pandas + SQL avançado | — |

### Recomendação do time (alinhada à trilha-iniciantes)

**Para IA (destino da trilha):** siga a ordem da trilha — **Python sintaxe → SQL → pandas + SQL
avançado em paralelo**. Eles convergem no mês 4 no projetinho "consultar em SQL + analisar em
Python", que é o entregável que comprova a dupla.

**Para dados/analytics puro:** **SQL primeiro** (4–6 semanas, SQLBolt → SQLZoo → BigQuery
sandbox) porque dá porta de entrada mais rápida em vaga de analista, depois Python.

**Em qualquer caso, o segredo é o projetinho final:** pegue um dataset público, **responda
perguntas em SQL** (com JOIN, GROUP BY e uma CTE) e **faça a mesma análise em pandas** no Colab,
gerando gráficos. Quem faz isso uma vez, internaliza a dupla para sempre.

> **Não estude "SQL até o fim" e depois "Python até o fim".** Estude SQL até o ponto de fazer
> consultas reais, e Python até o ponto de mexer com pandas — e então **alterne na prática**,
> porque é assim que o trabalho real funciona.

---

## 6. Por que os dois, não "ou"

| Motivo | Explicação |
|--------|------------|
| **SQL é a língua dos dados** | Toda empresa guarda dados em bancos relacionais; toda vaga de dados/IA cobra SQL em entrevista |
| **Python é a língua da IA** | Análise (pandas), ML (scikit-learn) e integração com LLMs (SDKs) são Python |
| **As certificações assumem os dois** | AI-901, GAIA, NCA-GENL e as trilhas de cloud partem da premissa de SQL/Python básicos |
| **São gratuitas e não expiram** | Conhecimento de base não perde validade como uma certificação |
| **Multiplicam o resto** | SQL/Python são os alicerces sobre os quais AWS/Azure/GCP/Databricks constroem o valor |

---

## 7. Resumo executivo

1. **SQL para consultar e agregar** (respostas de negócio, BI, preparação); **Python para
   analisar, modelar e integrar IA** (EDA, ML, GenAI, automação).
2. Mínimo de SQL: `SELECT`/`WHERE`, `JOIN`, `GROUP BY`+`HAVING`, subqueries, **CTEs**.
   Mínimo de Python: sintaxe, listas/dicionários, funções, **pandas/numpy**.
3. Tudo gratuito: SQLBolt, SQLZoo, Mode, BigQuery sandbox + Curso em Vídeo, freeCodeCamp,
   Kaggle Learn.
4. Ordem: para IA, siga a trilha (**Python → SQL → juntos**); para dados/analytics, **SQL
   primeiro**. O que importa é terminar no projetinho **SQL + Python** publicado no GitHub.
5. **Não pule essa base para "ir direto à IA"** — é a armadilha nº1 da jornada.

---

*Fontes: trilha-iniciantes.md (repositório), SQLBolt, SQLZoo, Mode SQL Tutorial, freeCodeCamp,
Kaggle Learn, Curso em Vídeo. Links e preços de exame verificados em jul/2026.*

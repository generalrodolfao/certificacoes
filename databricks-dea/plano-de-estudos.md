# Databricks Certified Data Engineer Associate (DEA)

**Status:** Certificação Associate (versão do exam guide: **04/05/2026**)
**Nível:** Associate (engenharia de dados introdutória no Databricks)
**Pré-requisitos:** Nenhum formal. Recomendado ~6 meses de prática hands-on + curso Databricks Academy.
**Tempo de prova:** 90 minutos · **45 questões pontuadas** (múltipla escolha) + itens não pontuados
**Custo:** US$ 200 + impostos · **Validade:** 2 anos (recertificar refazendo a versão vigente)
**Idioma:** Disponível em **português (Brasil)** · **Entrega:** online proctored ou centro (Kryterion/Webassessor)

---

## 1. Metas

1. Dominar os **7 domínios** com prioridade para **Transformação (22%)**, **Ingestão (21%)** e **Lakeflow Jobs (16%)** — juntos = **59% da prova**
2. Acumular **60–100 horas** de estudo em **6–8 semanas** (~10h/semana)
3. Manter **≥ 80% nos simulados** do kit (`index.html`) antes de agendar
4. Fazer **2+ simulados completos** (30 questões, ~35–40 min) em condições reais
5. Fixar o que mais reprova na versão 2026: **Auto Loader × COPY INTO**, **triggers data-driven × time-based**, **Spark UI (skew/shuffle/spill)**, **ABAC/managed × external** e a **nomenclatura Lakeflow**

> **Dados oficiais da prova (exam guide mai/2026):** 45 questões pontuadas · 90 min · US$ 200 · nota de corte **não publicada** (comunidade estima ~70%) · validade 2 anos · retake 14 dias.

---

## 2. Cronograma (7 semanas · ~10h/semana · ~70h total)

| Semana | Foco | Recursos | Entregável |
|--------|------|----------|------------|
| **1** | Panorama + **D1 Intelligence Platform (6%)** | `material-de-estudo.md` (seções 1–2) + Exam Guide 04/05/2026 + criar conta **Free Edition/Community** | Conta hands-on criada; resumo de 1 página: lakehouse, Delta Lake, compute types |
| **2** | **D2 Data Ingestion (21%)** | `material-de-estudo.md` (seção 3) + `labs/auto-loader-vs-copy-into.py` + curso Academy *Data Ingestion with Lakeflow Connect* | Tabela própria Auto Loader × COPY INTO × Lakeflow Connect + lab executado |
| **3** | **D3 Transformation (22%)** | `material-de-estudo.md` (seção 4) + `labs/delta-lake-medallion.py` + `labs/time-travel.py` + docs Delta Lake | Pipeline bronze→silver→gold montado na Free Edition (mesmo sem dados reais) |
| **4** | **D4 Lakeflow Jobs (16%)** + pipelines declarativos | `material-de-estudo.md` (seção 5) + `labs/dlt-quality.py` + curso Academy *Deploy Workloads with Lakeflow Jobs* | Job com 2 tarefas e trigger data-driven criado; expectativas DLT testadas |
| **5** | **D5 CI/CD (10%)** + **D6 Troubleshooting (10%)** | `material-de-estudo.md` (seções 6–7) + docs (Git Folders, Bundles, Spark UI) | Bundle com 2 targets (dev/prod) versionado; nota dos 3 sintomas do Spark UI |
| **6** | **D7 Governance (15%)** + revisão | `material-de-estudo.md` (seção 8) + `labs/unity-catalog.py` + curso Academy *Data Management and Governance with Unity Catalog* | GRANT/masking/row filter praticados; `quickref.md` revisada |
| **7** | **Simulados + revisão de erros** | `index.html` (30 questões) + `estudo.html` + exam guide + simulados da comunidade | **2+ simulados ≥ 80%** + plano de correção dos erros por domínio |

**Distribuição semanal:** ~6h teoria + ~3h prática hands-on (Free Edition) + ~1h revisão/flashcards. Na Semana 7, simule **35–40 min sem pausa** (ritmo real ~2 min/questão).

---

## 3. Cursos e Recursos Oficiais

| Recurso | Link | Observação |
|---------|------|------------|
| **Exam Guide oficial (04/05/2026)** | https://www.databricks.com/sites/default/files/2026-05/databricks-certified-data-engineer-associate-exam-guide-may-2026-000.pdf | **Fonte da verdade** — escopo e pesos exatos |
| **AI Prep Guide (2026)** | https://www.databricks.com/learn/training/certification | Guia oficial de preparação das certificações |
| **Databricks Academy** | https://www.databricks.com/learn/training/login | Cursos self-paced oficiais (gratuitos na conta) |
| Curso instructor-led | Data Engineering with Databricks | Opção paga mais completa |
| **Free Edition / Community Edition** | https://community.cloud.databricks.com/ | **Essencial:** pratica Spark, Delta e notebooks de graça |
| **Documentação** | https://docs.databricks.com/ | Delta Lake, Unity Catalog, Auto Loader, Lakeflow Jobs |
| Registro do exame | https://www.webassessor.com/databricks | Kryterion/Webassessor — online ou test center |

> 💡 **Estratégia de conteúdo:** use **1 trilha principal** (Exam Guide + material do repo + Academy) até o fim. Material de terceiros (YouTube/Medium) **anterior a mai/2026 está desatualizado** — use com muita cautela, prefira os nomes Lakeflow.

---

## 4. Simulados (avaliar antes de agendar)

| Fonte | Observação |
|-------|------------|
| **Simulado deste repo** (`index.html`) | 30 questões distribuídas pelos 7 domínios; usado na Semana 6 como diagnóstico e na Semana 7 para bateria |
| **Slides de revisão** (`estudo.html`) | 20 slides por domínio — revisão rápida antes do simulado |
| **Comunidade** (r/databricks, blogs de SA) | Reforço, **nunca fonte primária** — os guias mudam rápido |

**Critérios de aprovação nos simulados:** **≥ 80%** de forma consistente em **2 simulados seguidos** antes de agendar. Errou? Revise o tópico no `material-de-estudo.md` no mesmo dia — entenda o **porquê**, não decore.

---

## 5. Agendamento da Prova (Kryterion / Webassessor)

- **Idioma:** selecione **Português (Brasil)** — o exame é oferecido em PT-BR.
- **Formato:** online proctored (webcam, sala silenciosa, mesa limpa) ou presencial em centro de testes.
- **Agendamento:** https://www.webassessor.com/databricks
- **Custo:** **US$ 200** + impostos por tentativa (sem cupom oficial de renovação). Retake: esperar **14 dias** e pagar novamente.
- **Antes de agendar:** documento com foto válido e nome idêntico ao cadastro; rodar o **system check** do proctor online.
- **Na prova:** nenhum material de consulta permitido; código vem em **SQL primeiro, PySpark depois**.
- **Resultado:** dado ao final; guarde o PDF no portal `credentials.databricks.com` e anote a validade de 2 anos.

---

## 6. Checklist Final (24–48h antes da prova)

- [ ] Fez **2+ simulados completos ≥ 80%** (`index.html`)
- [ ] Exam Guide **04/05/2026** baixado e relido por domínio
- [ ] Nomenclatura **Lakeflow** dominada (Jobs, Spark Declarative Pipelines, Automation Bundles, Git Folders, Lakeflow Connect)
- [ ] Diferencia **Auto Loader × COPY INTO × Lakeflow Connect** (quando usar cada)
- [ ] Sabe o fluxo **bronze→silver→gold** e os objetos **STREAMING TABLE × MATERIALIZED VIEW**
- [ ] **Triggers** decorados: scheduled (time) × file arrival / table update (data-driven)
- [ ] Comandos **Delta Lake**: MERGE, VERSION AS OF, RESTORE, OPTIMIZE/ZORDER, VACUUM (⚠️ retention)
- [ ] **Spark UI**: data skew, shuffle, disk spilling, OOM + run history do Lakeflow Jobs
- [ ] **Unity Catalog**: managed × external, GRANT/REVOKE/DENY, column masking, row filters, ABAC
- [ ] **`quickref.md`** revisada (seções 1–11)
- [ ] Documento com foto válido + nome idêntico + **prova marcada em PT-BR** + system check
- [ ] Descansou bem na véspera e chegou 15 min antes

**Estratégia no dia:** leia a última frase primeiro → identifique o requisito (latência, volume, frequência, governança) → elimine distratores → cuidado com absolutos (sempre/nunca) → máximo 2 min/questão, marque e volte → revise as não respondidas.

---

## 7. Recursos Oficiais

| Recurso | Link |
|---------|------|
| Página do exame | https://www.databricks.com/learn/certification/data-engineer-associate |
| Exam Guide (04/05/2026) | https://www.databricks.com/sites/default/files/2026-05/databricks-certified-data-engineer-associate-exam-guide-may-2026-000.pdf |
| Databricks Academy | https://www.databricks.com/learn/training/login |
| Free Edition / Community | https://community.cloud.databricks.com/ |
| Documentação | https://docs.databricks.com/ |
| Registro do exame | https://www.webassessor.com/databricks |
| Simulado deste repo | `index.html` (30 questões) |
| Slides de revisão | `estudo.html` |
| Cola sheet | `quickref.md` |
| Guia completo | `material-de-estudo.md` |
| Trilha do time | `../trilhas/trilha-databricks.md` |

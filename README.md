# Jornada de Certificações — Dados & IA

Sua jornada de preparação para certificações de **nuvem, dados e inteligência artificial**
(AWS, Azure, GCP, Databricks). Siga as etapas na ordem — cada uma tem links diretos
para o material.

> ⚠️ **As certificações mudam rápido.** Antes de agendar qualquer prova, confirme o status
> do exame na página oficial do provedor (AWS, Microsoft Learn, Google Cloud, Databricks Academy).

---

## Etapa 1 — Defina a estratégia

Comece por aqui para decidir **o quê** certificar e **em que ordem**. Inclui benchmarks
de esforço, custo, salário e a matriz de escolha da cloud.

- 📍 **Trilha estratégica** — [trilha-estrategica.md](trilhas/trilha-estrategica.md)
  (roadmap de 12 meses, decisão IA > dados, como escolher a cloud, retorno do investimento)

---

## Etapa 2 — Escolha a trilha

Cada trilha tem fases (fundamental → associate → professional), esforço em horas,
custo, recursos oficiais e uma seção de **benchmarks e comparações**.

| Cloud | Trilha | Questões |
|---|---|---|
| ☁️ **AWS** | [trilha-aws.md](trilhas/trilha-aws.md) | [questoes-aws.md](trilhas/questoes-aws.md) |
| 🔵 **Azure** | [trilha-azure.md](trilhas/trilha-azure.md) | [questoes-azure.md](trilhas/questoes-azure.md) |
| 🟩 **GCP** | [trilha-gcp.md](trilhas/trilha-gcp.md) | [questoes-gcp.md](trilhas/questoes-gcp.md) |
| 🟣 **Databricks** | [trilha-databricks.md](trilhas/trilha-databricks.md) | [questoes-databricks.md](trilhas/questoes-databricks.md) |

> 💡 **Dica:** profundidade vence amplitude — escolha **uma** trilha e vá até o fim.
> Foco em IA: priorize as certificações de IA generativa e agentes, onde o mercado mais cresce.

---

## Etapa 3 — Simule o exame geral

Simulado de 40 questões cobrindo os 4 domínios (estratégia, AWS, Azure, GCP),
com nota por domínio e gráfico de radar. Aprovação ≥ 70%.

- 🎯 **Simulado geral** — [simulado.html](trilhas/simulado.html)

---

## Etapa 4 — Prepare a prova específica

Cada kit completo segue o mesmo padrão: material de estudo, cola rápida, plano de
estudos, laboratórios práticos, simulado e slides.

| Kit | Material | Cola | Plano | Labs | Simulado | Slides |
|---|---|---|---|---|---|---|
| **AWS Cloud Practitioner (CLF-C02)** | [material](aws-cp/material-de-estudo.md) | [quickref](aws-cp/quickref.md) | [plano](aws-cp/plano-de-estudos.md) | [labs](aws-cp/labs/) | [index.html](aws-cp/index.html) | [estudo.html](aws-cp/estudo.html) |
| **Azure AI Fundamentals (AI-901)** | [material](az901/material-de-estudo.md) | [quickref](az901/quickref.md) | — | [labs](az901/labs/) | [index.html](az901/index.html) | [estudo.html](az901/estudo.html) |
| **Azure AI Engineer (AI-102/AI-103)*** | [material](az102/material-de-estudo.md) | [quickref](az102/quickref.md) | [plano](az102/plano-de-estudos.md) | [labs](az102/labs/) | [index.html](az102/index.html) | [estudo.html](az102/estudo.html) |

\* AI-102 foi aposentada e o conteúdo é base para **AI-103** (Azure AI Apps and Agents) e **AI-300** (MLOps).

### Bônus — comparativos Azure

- [Foundry vs Bedrock](az901/comparativos/foundry-vs-bedrock.md) · [Foundry vs OpenAI](az901/comparativos/foundry-vs-openai.md) · [Foundry vs LangChain](az901/comparativos/foundry-vs-langchain.md) · [resumo](az901/comparativos/resumo.md) · [Copilot vs Fabric vs Foundry](az901/copilot-vs-fabric-vs-foundry.md)

---

## Como este material foi criado

As trilhas e o kit AWS foram gerados pelo squad de agentes **certs-data-ai** (Opensquad)
— especialistas em estratégia, AWS, Azure, GCP e Databricks, com revisão de qualidade
dedicada. O squad vive em `~/projetos/squads/certs-data-ai/` e pode ser reexecutado via
`/opensquad` para regenerar ou estender as trilhas.

## Licença

Uso pessoal e educacional. Conteúdo gerado para apoio de estudos — não é material
oficial dos provedores de certificação.

# Trilha Anthropic (Claude) de Certificações — Dados e Inteligência Artificial

> **Atualizado em 2026.** Programa de certificação Anthropic verificado em julho/2026. A Anthropic lançou o **Claude Certification Program** em 12/03/2026 (junto com o Claude Partner Network, US$ 100 mi de investimento) e o expandiu em julho/2026 para **4 provas proctoradas** em 3 trilhas de função. Os nomes, códigos, preços e formatos refletem o catálogo vigente em julho/2026 (Exam Guides v1.0).

---

## 0. Resumo executivo — leia isto primeiro

- 🟢 **GRATUITO:** **Anthropic Academy** (anthropic.skilljar.com) — ~20 cursos oficiais com **certificado de conclusão gratuito** (Claude 101, AI Fluency, Prompt Engineering Fundamentals, Claude Code 101, Claude Platform 101, Building with the Claude API, Introduction to MCP, Agent Skills). Não são certificações proctoradas — são credenciais de conclusão, mas cobrem 90% do conteúdo das provas pagas.
- 🟢 **GRATUITO:** renovação das certificações (1 ano) e adesão ao Claude Partner Network no nível Registered.
- 🟡 **BARATO (< US$ 100):** **CCAO-F (US$ 99)** — Associate Foundations, para perfis não-técnicos. Com desconto de parceiro (Select/Preferred = 50% off), todas as provas caem para < US$ 90.
- 🔴 **ESSENCIAL:** **CCDV-F (US$ 125)** para engenheiros e **CCAR-F (US$ 125)** para quem projeta sistemas de agentes — são as credenciais que o mercado de parceiros/consultorias usa como "prova de competência Claude".
- **Validade: 12 meses**, renovação **gratuita e sem proctor** (assessment no Partner Academy).
- **Limitação importante:** as provas exigem vínculo com uma organização do **Claude Partner Network** (adesão gratuita). Não se agenda com e-mail pessoal.

---

## 1. Visão geral do ecossistema Anthropic de certificações

Diferente das clouds (AWS/Azure/GCP), a Anthropic não tem "níveis Foundational/Associate/Professional" formais — o programa é **baseado em função (role-based)**, em 3 trilhas:

| Trilha | Função | Certificação | Código | Preço |
|---|---|---|---|---|
| **Associate** | Uso prático de Claude (negócio/consultoria) | Claude Certified Associate, Foundations | **CCAO-F** | US$ 99 |
| **Developer** | Engenheiros que constroem com a API/Agent SDK | Claude Certified Developer, Foundations | **CCDV-F** | US$ 125 |
| **Architect** | Arquitetos de sistemas Claude em produção | Claude Certified Architect, Foundations | **CCAR-F** | US$ 125 |
| **Architect (avançado)** | Arquitetura em escala enterprise, governança, avaliação | Claude Certified Architect, Professional | **CCAR-P** | US$ 175 |

**Fatos-chave do programa (2026):**

- **Evolução:** a primeira credencial (CCAR-F) foi lançada em **12/03/2026**; em **julho/2026** chegaram a CCAO-F, CCDV-F e CCAR-P. As primeiras ~5.000 pessoas de empresas parceiras fizeram a CCAR-F sem custo; o preço de early access era US$ 99 e subiu para US$ 125 (Exam Guide v0.2, jun/2026).
- **Formato:** provas proctoradas de **120 min**, entrega pela **Pearson VUE** (online com proctor ou centro de testes), nota de aprovação **720/1000** (escala 100–1.000), badge digital **Credly**. Questões: CCAO-F 60 · CCDV-F 53 · CCAR-F 60 · CCAR-P 63.
- **Sem pré-requisitos obrigatórios** entre credenciais — é possível fazer qualquer prova diretamente (não há "lock"). As recomendações de experiência são apenas orientativas.
- **Registro:** exige membership no **Claude Partner Network** (grátis no nível Registered) — a certificação pertence ao **indivíduo**, não à empresa, mas o acesso às provas passa pela organização. Descontos por nível de parceiro são aplicados automaticamente no checkout.
- **Preparação oficial:** cursos gratuitos no Partner Academy (Skilljar) + **Exam Guides** (PDFs públicos — os *blueprints* oficiais com pesos de domínio) + provas práticas.

---

## 2. Trilha Anthropic focada em IA (ênfase) — o caminho principal

A Anthropic reposicionou o ecossistema em 2026: do *prompt engineering* pontual para **agentes e aplicações em produção**. A trilha abaixo reflete isso.

### Fase 1 — Fundamentos (GRATUITO, sem prova)
**Anthropic Academy — certificados de conclusão gratuitos** (anthropic.skilljar.com / anthropic.com/learn)

- Pré-requisito: nenhum. Custo: **US$ 0** (todos os cursos são gratuitos). Esforço total do caminho recomendado: **15–30 h**.
- Sequência recomendada para dados/IA:
  1. **Claude 101** — capacidades, limites e uso prático (2–4 h).
  2. **AI Fluency: Framework & Foundations** — quando usar IA, design de prompts, avaliação crítica e uso responsável (3–5 h).
  3. **Prompt Engineering Fundamentals** — o curso mais valioso da trilha: XML tags, system prompts, few-shot, chain-of-thought (3–6 h).
  4. **Claude Platform 101** + **Building with the Claude API** — API, autenticação, tool use, RAG, MCP e agentes (~8–12 h).
  5. **Claude Code 101** e **Introduction to MCP** / **Introduction to Agent Skills** — se for atuar com coding agents (4–8 h).
- ⚠️ **Atenção:** certificado de conclusão da Academy **NÃO** é a mesma coisa que a certificação proctorada. Não venda como "Claude Certified" no LinkedIn — use "Certificado de conclusão — Anthropic Academy".

### Fase 2 — Nível de praticante (opcional para o squad, BARATO)
**Claude Certified Associate, Foundations (CCAO-F)** — US$ 99 · 120 min · 60 questões · nota 720/1000

- Perfil: profissionais **não-técnicos** e de entrega (PM, marketing, ops, consultores, líderes) que usam Claude no dia a dia.
- Domínios (Exam Guide v1.0): prompting prático, avaliação de output, integração a workflows e uso responsável.
- Esforço: **20–30 h** | Dificuldade: 1–2/5 | **Barato: US$ 99 (< US$ 100).**
- **Ponto de vista do squad Dados & IA:** útil para perfis de consultoria/pre-sales e para provar fluência de negócio em IA. Para quem é técnico, a CCDV-F ou CCAR-F agregam mais.

### Fase 3 — Nível de praticante técnico (ESSENCIAL)
**Claude Certified Developer, Foundations (CCDV-F)** — US$ 125 · 120 min · 53 questões · nota 720/1000

- Perfil: engenheiros que constroem e publicam aplicações e agentes com Claude.
- Domínios (Exam Guide v1.0): **Claude API** (Messages API, streaming, contexto), **tool use / function calling**, **MCP**, otimização de modelo (custo, prompt caching, escolha de modelo), integração e **segurança** (prompt injection, PII).
- Esforço: **40–60 h** | Dificuldade: 3/5 | Pré-requisito recomendado: Fase 1 (Academy — *Building with the Claude API*).
- **É a certificação central da trilha para o squad**: cobre exatamente o que o mercado pede (API + tool use + agentes + custo).

**Claude Certified Architect, Foundations (CCAR-F)** — US$ 125 · 120 min · 60 questões · nota 720/1000

- Perfil: solution architects que **desenham e colocam em produção** sistemas Claude — a primeira credencial lançada (mar/2026) e a mais reconhecida do programa até aqui.
- Domínios (Exam Guide v1.0): **Claude Code**, **Claude Agent SDK**, **Claude API**, **MCP** e design de aplicações de produção (RAG, avaliação, observabilidade, custo).
- Esforço: **50–70 h** | Dificuldade: 3–4/5.
- Para o squad: escolha CCDV-F (se o foco é construir/API) ou CCAR-F (se o foco é arquitetura/agentes). Fazer as duas é o caminho completo.

### Fase 4 — Nível profissional (evolução)
**Claude Certified Architect, Professional (CCAR-P)** — US$ 175 · 120 min · 63 questões · nota 720/1000

- Perfil: arquitetos experientes liderando **deployments enterprise em escala**.
- Domínios (Exam Guide v1.0): arquitetura de solução e integração, **otimização em escala** (custo, latência, disponibilidade), **governança** (segurança, compliance, avaliação de riscos) e liderança técnica com stakeholders.
- Esforço: **70–90 h** | Dificuldade: 4–5/5 | Recomendado após CCAR-F + experiência real de produção.

### Resumo da trilha de IA

| Fase | Certificação | Código | Nível | Status 2026 | Esforço |
|---|---|---|---|---|---|
| 1 | Anthropic Academy (cursos gratuitos) | — | Fundamentos | ✅ Gratuito | 15–30 h |
| 2 | Associate Foundations | CCAO-F | Praticante | ✅ Disponível | 20–30 h |
| 3 | Developer Foundations | CCDV-F | Praticante técnico | ✅ Disponível | 40–60 h |
| 3 (alt.) | Architect Foundations | CCAR-F | Arquitetura | ✅ Disponível (1ª, mar/26) | 50–70 h |
| 4 | Architect Professional | CCAR-P | Profissional | ✅ Disponível (jul/26) | 70–90 h |

---

## 3. Claude no portfólio de nuvens (AWS Bedrock / Google Vertex / Microsoft Foundry)

A certificação Anthropic **não substitui** certificações de nuvem — ela se encaixa como a camada de **"modelo/LLM-native"** sobre a infraestrutura de nuvem:

- **Amazon Bedrock** — Claude disponível como FM gerenciado (`anthropic.claude-*`), com Knowledge Bases, guardrails e agentes do Bedrock. Combine com a trilha AWS (AIF-C01 → AIP-C01): a AIF cobra *conceito* de Foundation Models; a CCDV-F/CCAR-F cobra o *uso profundo* do próprio Claude (tool use, MCP, Agent SDK), o que a AWS não cobre em profundidade.
- **Google Vertex AI** — Claude disponível com endpoints globais/multi-region e integração a Model Garden. Combine com as certs GCP (Professional ML Engineer / Vertex AI).
- **Microsoft Foundry (Azure AI Foundry)** — Claude disponível como modelo gerenciado no catálogo do Azure. Combine com AI-102/AI-103 para clientes enterprise Microsoft.
- **Claude API (first-party)** — o contexto de maior profundidade (extended thinking, adaptive thinking, prompt caching) está na API própria da Anthropic — que é exatamente o que as provas da Anthropic testam.

**Visão prática para o squad Dados & IA:**
```
Cloud (um hyperscaler)  +  Modelo (Anthropic Claude)
   AWS/Azure/GCP            Certificação Anthropic
   └─ infra, governança,    └─ proficiência profunda em Claude:
        RAG/agentes na nuvem     API, tool use, MCP, agentes
```
A ordem recomendada é: **cloud primeiro (fundação de infra) → Anthropic depois (especialização em LLM)** — ou Anthropic antes se o foco for 100% aplicações de IA sobre API própria, sem interesse em infra de nuvem.

---

## 4. Detalhamento por certificação

| Certificação | Código | Nível | Duração / Questões | Preço | Pré-requisitos | Esforço estimado |
|---|---|---|---|---|---|---|
| Academy (cursos) | — | Fundamentos | autopaced / ~20 cursos | **US$ 0** | Nenhum | 15–30 h |
| Associate Foundations | CCAO-F | Praticante | 120 min / 60 | US$ 99 | Nenhum (Academy recomendado) | 20–30 h |
| Developer Foundations | CCDV-F | Praticante técnico | 120 min / 53 | US$ 125 | Nenhum (Building with API) | 40–60 h |
| Architect Foundations | CCAR-F | Arquitetura | 120 min / 60 | US$ 125 | Nenhum (CCDV-F recomendado) | 50–70 h |
| Architect Professional | CCAR-P | Profissional | 120 min / 63 | US$ 175 | CCAR-F + 2 anos em produção | 70–90 h |

**Recursos oficiais por exame:**

- **Exam Guides (v1.0, jul/2026)** — PDFs públicos no Partner Academy com pesos de domínio, formato e escopo exato. **É o documento mais útil para preparar** (na prática, são "o que a Anthropic define que um engenheiro de Claude competente sabe").
- **Anthropic Partner Academy** (anthropic-partners.skilljar.com) — cursos de preparação gratuitos por credencial (via Skilljar, abertos a todos, mesmo sem vínculo de parceiro).
- **Anthropic Academy pública** (anthropic.skilljar.com) — ~20 cursos gratuitos com certificado de conclusão.
- **Docs oficiais** (platform.claude.com/docs e docs.anthropic.com) — API, MCP, Claude Agent SDK, prompt engineering.
- **Curso gratuito do GitHub** — *anthropics/courses* (Prompt Engineering Interactive Tutorial, tool use, RAG) — o mesmo material que a Academy usa.
- **Materiais de terceiros:** guias da comunidade (LOW/CODE, spectrumailab, datrick) e cursos preparatórios. Use com cautela — o programa é novo e muda rápido.

---

## 5. Ponto de junção entre as trilhas

```
Anthropic Academy (US$ 0)
   │
   ├── CCAO-F (negócio/consultoria) ───► CCAR-P
   │
   └── CCDV-F (engenheiros) ──► CCAR-F (arquitetura) ──► CCAR-P
                                    │
   Cloud (opcional, complementar):  ├── AWS Bedrock  (AIF-C01 / AIP-C01)
                                    ├── Google Vertex (GCP GenAI)
                                    └── MS Foundry   (AI-102/AI-103)
```

- **CCDV-F + CCAR-F** cobrem o ciclo completo "construir aplicação → colocar agentes em produção" — combinação de maior valor no mercado em 2026 (IA generativa/agentes é o topo da demanda).
- As provas **não se renovam em cadeia** como as da AWS (passar na CCAR-F não renova a CCDV-F automaticamente) — cada credencial tem validade própria de 12 meses.
- Certificação de nuvem continua sendo exigida por vagas de arquitetura/infra; a Anthropic agrega **profundidade de LLM**, não substitui.

---

## 6. Componentes-chave que caem na prova

| Componente | Papel na trilha Claude | Onde cai |
|---|---|---|
| **Claude API / Messages API** | Chamadas, system prompts, streaming, stop reasons, max_tokens | CCDV-F, CCAR-F |
| **Tool use (function calling)** | O modelo chama funções externas definidas pelo dev; loop de ferramentas | CCDV-F, CCAR-F |
| **MCP (Model Context Protocol)** | Padrão aberto de integração de Claude a ferramentas/dados externos | CCDV-F, CCAR-F, Academy |
| **Claude Agent SDK** | Infra de agentes (memória, permissões, subagentes, loops) que move o Claude Code | CCAR-F, CCAR-P |
| **Claude Code** | Agente de coding da Anthropic (CLI/IDE, subagents, skills, hooks) | CCAR-F, Academy |
| **RAG** | Recuperação de dados proprietários + injeção em contexto; embeddings | CCDV-F, CCAR-F |
| **Prompt engineering** | System prompts, XML tags, few-shot, chain-of-thought, avaliação | Todas + Academy |
| **Prompt caching / contexto** | Redução de custo em contextos longos; janelas de 200k/1M tokens | CCDV-F, CCAR-P |
| **Segurança (ASL, jailbreaks, prompt injection)** | IA responsável, Constitution, modelos por ASL, PII, red-teaming | CCAR-P, Academy |

---

## 7. Plano de renovação (validade — 12 meses)

Todas as certificações Anthropic valem **12 meses** e a renovação **no prazo é gratuita e sem proctor** (assessment no Partner Academy). Detalhes:

- ✅ **Renovar dentro da janela de validade** = assessment gratuito, sem refazer a prova proctorada.
- ❌ **Deixar expirar** = pagar a taxa integral de novo ($99–$175).
- 🔄 **Provas feitas antes de 30/06/2026** (validade antiga de 6 meses) foram automaticamente estendidas para 12 meses a partir da emissão.
- 📌 As credenciais **não** renovam em cadeia — mantenha cada uma dentro do prazo (defina lembretes no portal do Partner Academy / Pearson VUE).

**Checklist de renovação:**
- [ ] Anotar a data de expiração de cada badge no Credly
- [ ] Revisar o Assessment de renovação ~30 dias antes do vencimento (gratuito, sem proctor)
- [ ] Se a credencial expirar, revalidar a experiência antes de repagar a prova

---

## 8. Dicas específicas de prova (dados/IA)

**Gerais:**
- Leia o **Exam Guide v1.0** de cada prova — os pesos de domínio definem onde investir. Ex.: a CCDV-F é pesada em API + tool use + MCP; a CCAR-P em escala/governança.
- Aprovação em **720/1000** — errar até ~25–30% ainda passa, mas os cenários de produção (custo, latência, segurança) costumam eliminar alternativas.
- Provas exigem **raciocínio de cenário**, não decoreba: leia o requisito não-funcional (custo por token, latência, compliance) e escolha a opção mais simples/segura/barata.

**CCAO-F:** prompting prático, avaliação crítica de output, quando (não) usar IA, uso responsável. Sem código.

**CCDV-F:** domine o **loop de tool use** (tool_use → tool_result), **MCP** (o que é, quando usar, servidores MCP), **RAG** (quando usar vs. fine-tuning), **escolha de modelo por tarefa** (Opus vs. Sonnet vs. Haiku — custo/qualidade), **prompt caching** e **estrutura de system prompts** (XML tags). Atenção a cenários de **custo de tokens** e de **segurança** (prompt injection).

**CCAR-F/CCAR-P:** enfoque em **produção**: arquitetura de agentes (Agent SDK, subagentes, permissões, memória), **avaliação** de sistemas (evals, modelos de avaliador), **observabilidade** (tracing, métricas de custo/latência), **governança** (guardrails, PII, compliance, políticas ASL) e **escala** (cache, batching, endpoint/rota por tarefa).

**Custos totais da trilha completa (sem desconto):** CCAO-F $99 + CCDV-F $125 + CCAR-F $125 + CCAR-P $175 = **US$ 524**.
Com desconto de parceiro (Select/Preferred = 50% off, padrão do mercado em 2026) ≈ **US$ 262**.
**Trilha essencial para o squad (Academy grátis + CCDV-F):** **US$ 125** (ou ~US$ 62 com desconto).

---

## Benchmarks e Comparações

### 1. Benchmark interno da trilha Anthropic

| Certificação | Código | Esforço (h) | Custo | Dificuldade (1–5) | Tempo típico de preparo |
|---|---|---|---|---|---|
| Academy (cursos gratuitos) | — | 15–30 h | **US$ 0** | 1 | 2–4 semanas |
| Associate Foundations | CCAO-F | 20–30 h | US$ 99 | 1–2 | 3–5 semanas |
| Developer Foundations | CCDV-F | 40–60 h | US$ 125 | 3 | 1–2 meses |
| Architect Foundations | CCAR-F | 50–70 h | US$ 125 | 3–4 | 1,5–2 meses |
| Architect Professional | CCAR-P | 70–90 h | US$ 175 | 4–5 | 2–3 meses |

### 2. Comparação com o padrão do time

| Métrica | AWS | Azure | GCP | Databricks | **Anthropic** |
|---|---|---|---|---|---|
| Esforço trilha IA completa | ~410–530 h | ~175–255 h | ~105–165 h | ~150–250 h | **~20–60 h** (essencial) / ~170–250 h (4 provas) |
| Custo trilha IA completa | ~US$ 400–650 | ~US$ 363–528 | ~US$ 398–523 | ~US$ 200–400 | **~US$ 0–200** (essencial) / ~US$ 262–524 (4 provas) |
| 1ª certificação de IA | AIF-C01 (50–70 h) | AI-901 (20–30 h) | GenAI Leader (10–20 h) | Fundamentals | **Academy (gratuito, 15–30 h)** |
| Dificuldade das provas | Média-alta | Média | Alta | Média | **Média** (CCAR-P alta) |
| Reconhecimento de mercado | Muito alto | Alto | Alto | Alto (databricks-heavy) | **Em ascensão (programa de 2026)** |
| Renovação | 3 anos | Fundamentals vitalícia; Associate 1 ano | 3 anos (renewal) | 1 ano (renewal) | **12 meses, gratuita e sem proctor** |
| Salário médio EUA (2026) | Alto | Alto | Topo | Alto | **Combinado com cloud = alto** |
| Melhor para | Cloud-native, mercado amplo | Enterprise Microsoft | Data/ML profundo | Lakehouse + IA | **Profundidade em LLM/agentes, custo baixo** |

> **Nota de honestidade:** os números da Anthropic consideram a **trilha essencial** (Academy gratuita + 1–2 provas com desconto de parceiro, cenário típico 2026). As 4 provas sem desconto custam US$ 524 e ~170–250 h de esforço — comparável a uma trilha de nuvem, mas sem o reconhecimento histórico delas.

### 3. Benchmark de mercado IA 2026 (ordem de demanda)

IA generativa/agentes > engenharia de dados > ML/MLOps > analytics

### 4. Quando escolher Anthropic vs hyperscalers

| Perfil | Recomendação |
|---|---|
| Engenheiro de IA que constrói apps/agentes com LLM (API própria, sem foco em infra) | **Anthropic primeiro** (Academy + CCDV-F + CCAR-F) — menor esforço/custo para proficiência LLM real |
| Arquitetura enterprise com exigência de cloud (vagas, compliance, infra) | **Cloud primeiro** (AWS/Azure/GCP) + Anthropic como diferencial |
| Consultoria/pre-sales de IA | **CCAO-F** (prova fluência de negócio) + uma credencial técnica leve |
| Já certificado em AWS Bedrock / Vertex / Foundry | **Anthropic como especialização de modelo** — complementa, não substitui |
| Recurso escasso = tempo | **Anthropic** (~20–60 h para a trilha essencial vs ~105–530 h das clouds) |
| Recurso escasso = orçamento | **Anthropic** (~US$ 0–200 vs ~US$ 363–650 das clouds) |

### 5. Ponto de vista Anthropic

- **Onde vence:** foco 100% em Claude/LLMs — testa exatamente o que os agentes de produção usam (tool use, MCP, Agent SDK, RAG, avaliação), coisa que certs de nuvem só arranham; **custo baixíssimo** (US$ 0–200); Academy gratuita com material de primeira qualidade; renovação gratuita de 12 meses; é a **primeira certificação proctorada de um frontier lab** (OpenAI ainda não tem equivalente individual em jul/2026), o que dá vantagem de primeiro-movimento.
- **Onde perde:** **não é certificação de nuvem** (não cobre infra, IAM, rede, MLOps em escala cloud); **reconhecimento ainda menor** — o programa tem 4 meses e menos visibilidade que AWS/Azure/GCP em vagas e filtros de RH; **ecossistema em formação** (poucos simulados/materiais de terceiros, exam guides mudam sem aviso, registro depende de parceiro); **validade curta (12 meses)** exige renovação recorrente; programas de cloud com desconto de cupom e recertificação em cadeia saem mais baratos em re-exames a longo prazo.

---

*Fonte: claude.com/blog/four-role-based-claude-certifications (jul/2026), anthropic.com/news (Claude Partner Network, mar/2026; Services Track, jun/2026; RSP v3.x), Exam Guides v1.0 (jul/2026), anthropic.skilljar.com e anthropic-partners.skilljar.com (Partner Academy), Pearson VUE (Claude Certification Program), platform.claude.com/docs (modelos, contexto, pricing). Verifique sempre o Exam Guide oficial antes de agendar.*

# CCAO-F Quick Reference — Cola Sheet

**Claude Certified Associate — Foundations (CCAO-F)** — Anthropic Claude Certification Program (2026)
Público **não-técnico** (operações, marketing, PM, educação, comunicação, consultoria) · Sem código/API
Aprovação: **720/1000** (escala 100–1.000) | Duração: **120 min** | **60 questões** (múltipla escolha + múltiplas respostas; a questão diz quantas marcar)
Preço: **US$ 99** | Entrega: **Pearson VUE** (online proctored ou centro de testes) | Validade: **12 meses** (renovação gratuita, sem proctor, no Partner Academy)
Badge: **Credly** | Pré-requisito: nenhum (Academy gratuita recomendada) | Esforço: **30–50 h**

---

## 1. Os 7 Domínios e Pesos (memorize)

| # | Domínio | Peso |
|---|---------|------|
| 2 | **Output Evaluation and Validation** | **21%** |
| 4 | **Workflow Integration and Solution Design** | **16%** |
| 6 | **Governance, Risk, and Responsible Use** | **15%** |
| 1 | **Prompting and Task Execution** | **14%** |
| 3 | **Product and Model Selection** | **12%** |
| 5 | **Configuration and Knowledge Management** | **12%** |
| 7 | **Troubleshooting and Optimization** | **10%** |

Avaliação + Workflow + Governança = **52%**. Dois maiores = Avaliação (21%) e Workflow (16%).

---

## 2. As 3 Grandes Ideias da Prova

1. **Verifique antes de confiar.** Confiança ≠ precisão. Claude pode ser fluente e inventar citações, números e fatos (hallucination). Autoavaliação de confiança **não** é validação.
2. **Case a técnica/modelo à tarefa.** Haiku para simples/volume, Sonnet como padrão, Opus para complexo, Fable para fronteira/agentes longos. Projeto (Project) para consistência.
3. **Proteja dados e mantenha humano responsável.** Anonimize dados regulados antes de enviar; credenciais nunca em prompts; decisões de alto impacto exigem humano.

---

## 3. Prompting (14%)

**Prompt bom = CRaFF:** **C**ontexto · **R**elevância (papel/tarefa) · **F**ormato de saída · **F**ontes/restrições.

- **Few-shot (exemplos):** incluir exemplos = resultados **consistentes/repetíveis** (pegadinha clássica: "como gerar quiz no mesmo formato?" → exemplos + formato explícito)
- **Especificar:** público-alvo + restrições + formato conserta saída vaga
- **System prompt / Project:** instruções persistentes valem para toda conversa
- **Decomponha** tarefas grandes em etapas claras

---

## 4. Avaliação e Validação de Output (21%) — o maior

- **Hallucination:** conteúdo fluente e confiante, porém falso — inclusive citações/URLs fabricadas
- **Validação sólida:** a fonte existe? · apoia a afirmação específica? · números/datas batem? · sem fonte = **não verificado**
- **URL anexada ≠ verdade** — pode ser fabricada ou irrelevante
- **"Qual sua confiança?" não valida nada** → pegadinha nº 1
- **Revisão humana obrigatória:** contratos, financeiro, compliance, saúde, conteúdo regulado

---

## 5. Modelo → Tarefa (12%)

| Modelo | Perfil | Quando usar |
|--------|--------|-------------|
| **Haiku 4.5** | Mais rápido/barato | Perguntas rápidas, resumo simples, extração, classificação, **alto volume** |
| **Sonnet 5** | **Padrão / equilíbrio** | Escrita, análise, pesquisa, workflows — **não sabe? Escolha Sonnet** |
| **Opus 5** | Raciocínio complexo | Multi-etapa, **trade-offs sutis**, alto impacto, pesquisa profunda |
| **Fable 5** | Fronteira (topo 2026) | Projetos grandes/longos, agentes de longo horizonte |

- Simples + volume → **Haiku** · Complexo + nuances → **Opus** · Dúvida → **Sonnet**
- Modelo mais caro para tudo = desperdício; mais barato para tudo = falha nos difíceis

---

## 6. Workflow Integration (16%)

1. Identifique passo **repetitivo e bem definido**
2. Defina **entrada e saída** de cada etapa
3. **Piloto com revisão humana** antes de ampliar
4. Documente o processo
5. **Dados internos → Claude Projects com knowledge sources** (arquivos anexados)

Padrão de resposta: "decompor, definir entrada/saída, pilotar com revisão humana" — **nunca** substituir tudo de uma vez sem teste, **nunca** Claude agir sozinho em decisão crítica.

---

## 7. Configuração e Gestão de Conhecimento (12%)

**Claude Project:** espaço de trabalho com **instruções customizadas persistentes** + **arquivos de conhecimento**.

- "Terminologia interna errada?" → adicionar glossário às **instruções customizadas** + anexar fontes
- **Atualize** os arquivos de referência quando políticas mudarem (arquivo velho = resposta errada com cara de certa)
- **Verifique** que os anexos são a versão corrente

---

## 8. Governança, Riscos e Uso Responsável (15%)

**Dados sensíveis/regulados — o padrão que sempre cai:**

| Ação | ✅/❌ |
|---|---|
| **Anonimizar/redigir identificadores antes de enviar** | ✅ |
| Enviar como está "porque é interno" | ❌ |
| Pedir a Claude "não reter" os dados | ❌ (não é garantia) |
| Abandonar a tarefa se a anonimização permitir prosseguir | ❌ |
| Colocar senhas/credenciais em prompts | ❌ **nunca** |

**4 práticas:** anonimizar PII · escalar decisões legais/compliance a humano · segredos fora de prompts · "interno" ≠ automaticamente seguro.

**ASL (AI Safety Levels):** níveis de salvaguarda da **Responsible Scaling Policy** conforme capacidade do modelo. ASL-2 = rotina · ASL-3 = capacidades potencialmente perigosas exigem classificadores/segurança reforçada. **Recusas em áreas sensíveis = comportamento esperado**, não defeito.

**Constitutional AI:** treinamento por princípios escritos (Claude Constitution) — base da recusa responsável.

---

## 9. Troubleshooting e Otimização (10%)

| Sintoma | Correção nº 1 |
|---|---|
| Saída vaga/genérica | **Mais contexto + público + formato** (não "pedir capricho") |
| Formato inconsistente | Few-shot + formato explícito |
| Ignora contexto da empresa | Project com instruções + fontes |
| Informação desatualizada | Atualizar conhecimento/anexos |
| Workflow lento (idas e voltas) | Prompt completo de uma vez + templates |

---

## 10. Conceitos em 1 linha

| Conceito | Em uma linha |
|---|---|
| **Token** | Unidade de texto do modelo (~750 palavras ≈ 1.000 tokens); base de custo/limites |
| **Context window** | Texto que o modelo segura de uma vez (Haiku 200k; Sonnet/Opus/Fable 1M) |
| **System prompt** | Instruções persistentes da conversa/projeto |
| **Temperature** | Aleatoriedade da saída (baixa = consistente) |
| **Hallucination** | Saída fluente e confiante, porém falsa |
| **RAG** | Conectar Claude a dados próprios (recupera trecho relevante + injeta no contexto) — "usar documentos internos" |
| **Fine-tuning** | Ajustar o modelo com dados próprios (pesado; geralmente RAG/fontes primeiro) |
| **Agentes** | Claude executa tarefas multi-etapa com autonomia e ferramentas |
| **Tool use** | Claude chama funções/ferramentas externas e usa o resultado |
| **MCP** | Padrão aberto de integração de Claude a ferramentas/dados externos |
| **ASL** | Níveis de salvaguarda da RSP (ASL-2, ASL-3) |
| **Constitutional AI** | Treinamento por princípios escritos (Claude Constitution) |

---

## 11. Erros Comuns (não caia nesses)

1. Confiar em **tom confiante** → verifique na fonte
2. **Autoavaliação de confiança** como validação → não é
3. **URL anexada = verdade** → confirme existência + suporte
4. Enviar **dados regulados "porque é interno"** → anonimize antes
5. Modelo **mais forte para tudo** → desperdício; case à tarefa
6. Modelo **barato para tarefa complexa** → falha no multi-etapa
7. **Automatizar decisão de alto impacto** sem humano → nunca
8. Ignorar **Project/instruções persistentes** → consistência = Project + fontes
9. **"Seja mais cuidadoso"** em vez de especificar → adicione contexto/formato
10. **Recusar IA por medo** quando anonimização resolve → prossiga com segurança

---

## 12. Estratégia de Prova

1. Leia a **última frase** primeiro ("melhor abordagem", "primeiro passo", "selecione 2")
2. Identifique o **tema** (validação, modelo, dados, workflow, Project, troubleshooting)
3. Aplique os padrões: verificar · casar modelo · anonimizar · humano responsável · Project
4. **"Selecione 2/3":** cada opção é um verdadeiro/falso independente
5. Cuidado com **absolutismos** ("sempre", "nunca", "confie em Claude")
6. **2 min por questão** (60 q / 120 min) — não trave; sinalize e volte
7. Foco em acertar os cenários óbvios → aprovação 720/1000

---

## 13. Recursos Rápidos

| Recurso | Link |
|---|---|
| Anthropic Academy (grátis) | https://anthropic.skilljar.com/ |
| Anthropic Learn | https://www.anthropic.com/learn |
| Partner Academy (Exam Guide + prep) | https://anthropic-partners.skilljar.com/ |
| Pearson VUE — Claude Certifications | https://www.pearsonvue.com/us/en/anthropic.html |
| Docs — modelos | https://platform.claude.com/docs/en/about-claude/models/overview |
| Docs — contexto | https://platform.claude.com/docs/en/build-with-claude/context-windows |
| Docs — prompt engineering | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview |
| Blog: 4 certificações | https://claude.com/blog/four-role-based-claude-certifications |
| Simulado deste repo | `index.html` (25 questões) |
| Slides de revisão | `estudo.html` |
| Material completo | `material-de-estudo.md` |
| Labs conceituais | `labs/` |

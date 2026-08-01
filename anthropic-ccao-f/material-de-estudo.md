# Guia de Estudo — Claude Certified Associate, Foundations (CCAO-F)

> **Certificação:** Claude Certified Associate — Foundations (CCAO-F)
> **Programa:** Claude Certification Program (lançado mar/2026, expandido jul/2026)
> **Público-alvo:** profissionais **não-técnicos** que usam Claude no trabalho (operações, marketing, PM, educação, comunicação, consultoria)
> **Nível:** Associate / Foundations — sem código, sem API
> **Duração da prova:** 120 minutos
> **Número de questões:** 60 (múltipla escolha e múltiplas respostas — cada questão informa quantas opções selecionar)
> **Nota de corte:** 720 / 1000 (escala 100–1.000)
> **Preço:** US$ 99
> **Entrega:** Pearson VUE (online com proctor ou centro de testes)
> **Validade:** 12 meses — renovação **gratuita e sem proctor** (assessment no Partner Academy)
> **Badge:** digital (Credly)
> **Pré-requisito:** nenhum. Recomendado concluir os cursos gratuitos da Anthropic Academy antes.
> **Esforço estimado:** 30–50 horas (o squad estima 20–30 h no `trilha-anthropic.md`; reserve mais margem para segurança).

---

## Índice

1. [Visão Geral e Domínios da Prova](#1-visão-geral-e-domínios-da-prova)
2. [Prompting e Execução de Tarefas (14%)](#2-prompting-e-execução-de-tarefas-14)
3. [Avaliação e Validação de Output (21%) — o maior domínio](#3-avaliação-e-validação-de-output-21--o-maior-domínio)
4. [Seleção de Produto e Modelo (12%)](#4-seleção-de-produto-e-modelo-12)
5. [Integração a Workflows e Design de Soluções (16%)](#5-integração-a-workflows-e-design-de-soluções-16)
6. [Configuração e Gestão de Conhecimento (12%)](#6-configuração-e-gestão-de-conhecimento-12)
7. [Governança, Riscos e Uso Responsável (15%)](#7-governança-riscos-e-uso-responsável-15)
8. [Troubleshooting e Otimização (10%)](#8-troubleshooting-e-otimização-10)
9. [Conceitos Essenciais — Glossário Técnico para Não-Técnicos](#9-conceitos-essenciais--glossário-técnico-para-não-técnicos)
10. [Modelos Claude — Quando Usar Cada Um](#10-modelos-claude--quando-usar-cada-um)
11. [Claude no Trabalho — Cenários de Uso](#11-claude-no-trabalho--cenários-de-uso)
12. [Erros Comuns de Prova](#12-erros-comuns-de-prova)
13. [Estratégia de Prova](#13-estratégia-de-prova)
14. [Recursos Oficiais de Estudo](#14-recursos-oficiais-de-estudo)

---

## 1. Visão Geral e Domínios da Prova

A **CCAO-F** valida que você consegue obter **resultados confiáveis e responsáveis** de Claude no trabalho do dia a dia. Ela **não** é uma prova de engenharia — o Exam Guide diz explicitamente que a prova **não é voltada a desenvolvedores** que constroem contra a API (isso é escopo das provas CCDV-F e CCAR-F).

A prova tem **7 domínios de conteúdo**, derivados da análise de tarefas de trabalho real (Exam Guide v1.0, vigente jul/2026):

| # | Domínio | Peso |
|---|---------|------|
| 1 | **Prompting and Task Execution** (Prompts e execução de tarefas) | 14% |
| 2 | **Output Evaluation and Validation** (Avaliação e validação de output) | 21% |
| 3 | **Product and Model Selection** (Seleção de produto e modelo) | 12% |
| 4 | **Workflow Integration and Solution Design** (Integração a workflows e design de soluções) | 16% |
| 5 | **Configuration and Knowledge Management** (Configuração e gestão de conhecimento) | 12% |
| 6 | **Governance, Risk, and Responsible Use** (Governança, riscos e uso responsável) | 15% |
| 7 | **Troubleshooting and Optimization** (Diagnóstico e otimização) | 10% |

> ⚠️ **Dica estratégica:** Avaliação de Output (21%) + Integração a Workflows (16%) + Governança (15%) somam **52% da prova**. Domine a ideia de **"verificar antes de confiar"** (hallucinations, citações), **integração segura no trabalho** e **uso responsável** — isso já cobre mais da metade do exame.

**Tipos de questão:** múltipla escolha (1 resposta) e múltiplas respostas (a questão informa quantas selecionar, ex.: "selecione 2"). São **cenários práticos** estilo "um knowledge worker quer integrar Claude ao fluxo X — qual a melhor abordagem?". Não existe decoreba de números de benchmark; o exame testa **julgamento**.

**O que NÃO cai na CCAO-F:** código/API (Messages API, streaming), MCP em profundidade, Claude Code, evals, observabilidade, preço por token. Esses tópicos pertencem à CCDV-F/CCAR-F. Na CCAO-F os conceitos técnicos aparecem **só conceitualmente** (ex.: saber o que é RAG, para que serve um Project).

---

## 2. Prompting e Execução de Tarefas (14%)

### 2.1 O que é um prompt

O **prompt** é a instrução que você dá a Claude: contexto, tarefa, restrições e formato de saída desejado. A qualidade do resultado depende muito mais da **clareza da instrução** do que de mágica.

### 2.2 Receita de prompt confiável (memorize)

Um prompt bom e repetível tem **5 elementos**:

| Elemento | Exemplo |
|---|---|
| **Papel (role)** | "Você é um analista de comunicação..." |
| **Contexto** | "A empresa está lançando um produto novo..." |
| **Tarefa específica** | "Escreva um e-mail de 5 linhas..." |
| **Restrições** | "...em tom formal, sem jargão, com no máximo 120 palavras" |
| **Formato de saída** | "...em bullets, com título e 3 tópicos" |

### 2.3 Técnicas que caem na prova

- **Few-shot (exemplos):** incluir 1–3 exemplos de bom resultado no prompt produz saídas **consistentes em formato e dificuldade** — é a resposta clássica para "como gerar conteúdo repetível?".
- **System prompt / instruções persistentes:** em um **Project**, as instruções customizadas valem para todas as conversas — não precisa repetir toda vez.
- **Specify (especificar):** para saídas vagas, adicione **público-alvo, restrições e formato** — "resuma para a diretoria" gera resultado diferente de "resuma para o time técnico".
- **Decomposição:** tarefas grandes rendem mais quando quebradas em etapas claras.
- **Iteração:** refinar o prompt com base no que ficou errado é parte normal do processo.

> 💡 **Mnemônico:** **CRaFF** — **C**ontexto, **R**elevância (papel/tarefa), **F**ormato, **F**ontes/restrições. Prompt sem formato de saída = resultado aleatório.

---

## 3. Avaliação e Validação de Output (21%) — o maior domínio

Este é o **domínio mais pesado da prova** (21%). A mensagem central: **nunca confie em aparência de confiança**.

### 3.1 Hallucinations (alucinações)

Claude pode gerar conteúdo **fluente e confiante** que é **fato incorreto** — inclusive citações, números de seções de lei, URLs e estatísticas que **parecem** reais e são inventadas.

Regras de ouro:
1. **Autoavaliação de confiança não é validação.** Perguntar "Claude, qual sua confiança?" **não prova nada** — modelos erram com confiança alta. Essa é uma pegadinha clássica da prova.
2. **Verifique afirmações factuais contra fonte autoritativa**, especialmente citações, datas, números e cláusulas.
3. **Uma URL anexada não garante veracidade** — a citação pode ser irrelevante ou fabricada. Confirme que a URL existe **e** sustenta a afirmação específica.
4. **Afirmação sem fonte verificável = não verificada.** Trate como rascunho, não como fato.

### 3.2 O que uma validação sólida inclui

- Conferir se cada fonte citada **existe** e **apoia** a afirmação atribuída a ela
- Checar se **números e datas** batem com o que as fontes realmente dizem
- Marcar afirmações sem fonte como **não verificadas** (em vez de assumir como fato)
- Revisar se a saída cobre **tudo** o que foi pedido (não só parte)
- Detectar **omissões, vieses e inconsistências** antes de compartilhar

### 3.3 Quando exigir revisão humana

- Decisões de **alto impacto** (contratos, financeiro, compliance, legal, saúde)
- Conteúdo **regulado** ou com risco de dano
- Quando o **tom confiante** do modelo não bastar para o contexto

> 💡 **Pegadinha nº 1 da prova:** "Claude parece confiante e cita uma seção de norma específica — posso usar?" → **NÃO**. Verifique na fonte autoritativa. **Pegadinha nº 2:** "Peça a Claude para avaliar a própria confiança" → **NÃO** — não é validação.

---

## 4. Seleção de Produto e Modelo (12%)

### 4.1 Produtos Claude (o que a prova chama de "product selection")

| Produto | Para quê |
|---|---|
| **Claude (app / chat)** | Uso direto: perguntas, redação, resumo, análise, brainstorm |
| **Claude Projects** | Espaço de trabalho com **instruções persistentes + arquivos de conhecimento** para tarefas recorrentes |
| **Artifacts** | Saída em janela separada (documento, planilha, código) para editar/colaborar |
| **Claude no celular / voz** | Uso em movimento |
| **Pesquisa (research)** | Busca de informações atualizadas com fontes |

### 4.2 Escolher o modelo certo (o que mais cai aqui)

A regra é **"casamento modelo × tarefa"**: o modelo mais caro/poderoso para tudo desperdiça orçamento e velocidade; o mais barato para tudo falha nas tarefas difíceis.

| Modelo | Posição | Melhor para |
|---|---|---|
| **Haiku** | Mais rápido e barato | Perguntas rápidas, resumos simples, extração de informação, classificação, tarefas repetitivas de alto volume |
| **Sonnet** | O **padrão / equilíbrio** (speed + inteligência) | **Quase tudo**: escrita, análise, pesquisa, workflows multi-etapa. **"Não sabe qual escolher? Escolha Sonnet."** |
| **Opus** | Raciocínio complexo de ponta | Tarefas multi-etapa com **trade-offs sutis**, pesquisa profunda, decisões de alto impacto, raciocínio estratégico |
| **Fable** | Fronteira (topo da linha, 2026) | Projetos grandes e longos, trabalho autônomo de longo horizonte (agentes). Cite como "topo da linha" se aparecer |

> 💡 **Padrão de decisão da prova:** tarefa **simples + alto volume** → Haiku · tarefa **complexa, multi-etapa, com trade-offs** → Opus · **dúvida** → Sonnet.

### 4.3 Quando NÃO usar IA / quando não usar Claude

- Informações sensíveis que a política **não permite** enviar (a menos que anonimizadas)
- Decisões que exigem **responsabilidade humana** (jurídico, compliance) sem revisão
- Conteúdo enganoso, difamatório ou perigoso
- Se um processo manual simples já resolve melhor do que a automação

---

## 5. Integração a Workflows e Design de Soluções (16%)

Este domínio testa **como você encaixa Claude no trabalho real**, não como você conversa com ele.

### 5.1 Boas práticas de integração

1. **Identifique um passo repetitivo e bem definido** do processo atual (ex.: resumir reuniões, rascunhar e-mails, padronizar relatórios)
2. **Defina entrada e saída esperadas** de cada etapa (quais arquivos entram, qual formato sai)
3. **Rode um piloto** com revisão humana antes de ampliar
4. **Documente o processo** para replicação
5. **Mantenha supervisão humana** em decisões de alto impacto

### 5.2 Quando Claude usa dados internos

Para Claude responder com base em documentos da sua empresa (políticas, manuais, bases de conhecimento), use **Claude Projects com knowledge sources** (arquivos anexados como fonte). Isso é o que a prova espera como resposta para "como fazer Claude usar nossos documentos?".

### 5.3 Exemplo de design de workflow

```
Entrada (arquivos da semana) → Claude resume em formato padrão → Humano revisa → Publica
```

- A tarefa é **delegada** (drafting), não **automatizada às cegas**: quem responde por falha é o humano.

> 💡 **Padrão de resposta da prova para integração:** "decompor o processo em etapas, definir entrada/saída, rodar piloto com revisão humana" — e nunca "substituir tudo de uma vez sem teste" nem "deixar Claude agir sozinho em decisões críticas".

---

## 6. Configuração e Gestão de Conhecimento (12%)

### 6.1 Claude Projects (cai bastante — é a "cara" técnica desta prova)

- **O que é:** um espaço de trabalho compartilhado no Claude onde você define **instruções customizadas persistentes** (system prompt do projeto) e **anexa arquivos** (knowledge sources) que Claude usa como referência em todas as conversas do projeto.
- **Para que serve:** tarefas recorrentes (ex.: revisar propostas no padrão da empresa) sem reescrever o contexto toda vez.
- **Na prova:** "como garantir que Claude use a terminologia interna?" → **adicione glossário/termos às instruções customizadas e aos arquivos de conhecimento do Project**.

### 6.2 Gestão de conhecimento

- **Organize e atualize** os arquivos de referência quando políticas mudarem
- **Verifique** que os arquivos anexados são a **versão corrente**
- Arquivos desatualizados produzem respostas erradas com aparência de corretas — cuidado com isso
- Defina quem mantém o conhecimento do projeto (governança do conteúdo)

---

## 7. Governança, Riscos e Uso Responsável (15%)

### 7.1 IA responsável / dados sensíveis (padrão que sempre cai)

Quando a política restringe o compartilhamento de **dados pessoais ou regulados**:

| Abordagem | Correto? |
|---|---|
| Anonimizar/redigir identificadores **antes** de enviar | ✅ **Correto** |
| Enviar como está "porque é interno" | ❌ |
| Pedir para Claude "não reter" os dados | ❌ (não é garantia) |
| Abandonar a tarefa quando a anonimização permitiria prosseguir | ❌ |
| Colocar senhas/credenciais no prompt | ❌ **Nunca** |

> 💡 **Hábito de prova:** para qualquer conjunto sensível, pergunte **"consigo anonimizar e ainda obter a resposta?"** — essa é a primeira pergunta, não a última.

### 7.2 Práticas de uso responsável (memorize as 4)

1. **Anonimize dados pessoais** antes de usar em prompts
2. **Escale decisões** com peso legal, de segurança ou compliance para um **humano responsável**
3. **Mantenha credenciais e segredos fora de prompts e conversas compartilhadas**
4. **"Tarefa interna" não é automaticamente segura** — dados sensíveis podem ser mal usados dentro da organização

### 7.3 ASL — AI Safety Levels (Responsible Scaling Policy)

- **O que é:** a **Responsible Scaling Policy (RSP)** da Anthropic atribui níveis de segurança (**AI Safety Levels**) aos modelos conforme suas capacidades.
- **ASL-2:** capacidades padrão — usadas com procedimentos de segurança de rotina.
- **ASL-3:** modelos com capacidades **potencialmente perigosas** (biologia, cibersegurança avançada) exigem **salvaguardas reforçadas**: classificadores em tempo real, segurança mais rígida do modelo e resposta rápida a jailbreaks.
- **Na prática para você:** Claude pode **recusar** pedidos em áreas de risco (duplo uso) — isso é comportamento esperado de IA responsável, não um defeito. Para a maioria do trabalho (redação, análise, resumo) você nunca notará.

### 7.4 Constitutional AI e Claude Constitution

- **Constitutional AI:** técnica de treinamento da Anthropic que ensina Claude a seguir **princípios escritos** (a **Claude Constitution**) para ser útil e honesto evitando danos — a base do comportamento "recusa responsável".
- Na prova: saber que Claude **tem princípios de segurança embutidos** e que recusas em áreas sensíveis são **esperadas**.

---

## 8. Troubleshooting e Otimização (10%)

### 8.1 Saída vaga, curta ou genérica? → especifique

O conserto mais confiável para output fraco é **adicionar contexto, restrições, público e formato de saída** — não trocar de modelo e não "pedir mais capricho".

| Sintoma | Correção nº 1 |
|---|---|
| Resposta vaga/genérica | Especificar público, objetivo e formato |
| Formato inconsistente | Few-shot (exemplos) + formato explícito |
| Ignora contexto da empresa | Project com instruções persistentes + fontes |
| Informação desatualizada | Atualizar conhecimento/anexos do Project |
| Resposta longa demais | Limitar palavras/comprimento no prompt |

### 8.2 Workflow lento demais (muitas idas e voltas)

- **Escreva prompts completos com todo o contexto de uma vez** (menos rodadas de esclarecimento)
- Padronize templates de prompt para tarefas recorrentes
- Use o modelo certo para o nível de esforço (Haiku para volume, Sonnet para o padrão)

### 8.3 Quando o problema NÃO é o modelo

- Se a fonte de conhecimento está desatualizada ou errada, o modelo produzirá errado **com aparência de certo** — corrija a fonte
- Se a tarefa não é adequada a IA (ex.: decisão regulada sem revisão humana), não é prompt que resolve — é processo

---

## 9. Conceitos Essenciais — Glossário Técnico para Não-Técnicos

A CCAO-F é não-técnica, mas você precisa conhecer os **conceitos** — eles aparecem em cenários de trabalho (ex.: "qual técnica permite Claude usar os documentos da empresa?").

| Conceito | O que é | Na prova, em uma linha |
|---|---|---|
| **Token** | Unidade de texto que o modelo processa (um pedaço de palavra; ~750 palavras ≈ 1.000 tokens). Base do custo e dos limites | "Por que uma tarefa é limitada por tamanho?" |
| **Context window** | Quantidade de texto que o modelo consegue "segurar" de uma vez (Haiku: 200k tokens; Sonnet/Opus/Fable: 1M tokens) | "Por que preciso resumir o documento para caber?" |
| **Prompt** | A instrução (contexto + tarefa + restrições + formato) dada ao modelo | Tudo — é o domínio 1 |
| **System prompt** | Instruções persistentes que valem para toda a conversa (no app: "custom instructions"; em Projects) | "Como garantir consistência entre conversas?" |
| **Temperature** | Parâmetro de **aleatoriedade** da saída: baixo (0) = mais determinístico/consistente; alto = mais criativo | "Como deixar saídas mais consistentes?" → temperatura baixa + formato explícito |
| **Hallucination** | Saída fluente e confiante, porém **falsa** (citações, números, fatos inventados) | Domínio 2 inteiro |
| **RAG (Retrieval-Augmented Generation)** | Técnica de **conectar Claude a dados próprios**: recupera o trecho relevante de documentos e injeta no contexto antes de responder | "Claude responder usando documentos internos" → RAG/Project com fontes |
| **Fine-tuning** | Treinar/ajustar o modelo com dados próprios — pesado; para a maioria dos casos de negócio **RAG resolve primeiro** | "Ajuste fino ou fontes?" → geralmente fontes/RAG antes |
| **Agentes (agents)** | Claude executando **tarefas multi-etapa com autonomia**, planejando passos e usando ferramentas | Contexto conceitual: "trabalho autônomo de longo horizonte" (Fable) |
| **Tool use (function calling)** | Claude **chama funções/ferramentas externas** definidas pela aplicação e usa o resultado para responder | Contexto conceitual (o detalhe técnico é da CCDV-F) |
| **MCP (Model Context Protocol)** | **Padrão aberto** da Anthropic para conectar Claude a ferramentas e fontes de dados externas | Conceitualmente: "padrão de integração de Claude a ferramentas" |
| **ASL (AI Safety Levels)** | Níveis de salvaguarda da **Responsible Scaling Policy** conforme a capacidade do modelo (ASL-2, ASL-3) | "Por que Claude recusa pedidos sensíveis?" → salvaguardas ASL |
| **Constitutional AI** | Treinamento baseado em princípios escritos (Claude Constitution) para ser útil e seguro | "O que fundamenta a recusa responsável de Claude?" |

> 💡 **Não precisa saber implementar nada disso** — precisa saber **o que é** e **para que serve** em cenários de negócio.

---

## 10. Modelos Claude — Quando Usar Cada Um

> **Fato 2026 (docs oficiais, platform.claude.com/docs):** a linha atual tem 4 modelos públicos. **Haiku** = mais rápido/barato · **Sonnet** = padrão equilibrado · **Opus** = raciocínio complexo · **Fable** = fronteira (lançado jun/2026, topo da linha, para trabalho autônomo longo).

| Modelo | Velocidade | Custo (por 1M tokens in/out) | Context window | Quando usar |
|---|---|---|---|---|
| **Haiku 4.5** | Rápido | Menor (~US$ 1 / 5) | 200k tokens | Perguntas rápidas, resumos simples, extração, classificação, alto volume |
| **Sonnet 5** | Rápido | Baixo (~US$ 3 / 15) | 1M tokens | **O padrão**: escrita, análise, pesquisa, workflows — **comece aqui** |
| **Opus 5** | Moderado | Alto (~US$ 5 / 25) | 1M tokens | Raciocínio **complexo/multi-etapa**, trade-offs sutis, alto impacto, pesquisa profunda |
| **Fable 5** | Lento | Mais alto (~US$ 10 / 50) | 1M tokens | Projetos grandes e longos, agentes de longo horizonte, poucas verificações |

**Regras de decisão que caem na prova:**
1. **Tarefa simples + repetitiva + alto volume** → **Haiku** (velocidade e custo)
2. **Não sabe qual escolher** → **Sonnet** (o equilíbrio)
3. **Tarefa complexa, multi-etapa, trade-offs sutis** → **Opus** (capacidade máxima de raciocínio)
4. **Fronteira / trabalho autônomo longo** → **Fable**
5. **Custo é medido por tarefa, não por token**: um modelo mais capaz pode concluir com menos idas e voltas — mas para o padrão do dia a dia, subir de modelo sem necessidade **desperdiça** orçamento e velocidade

---

## 11. Claude no Trabalho — Cenários de Uso

| Cenário | O que Claude faz | Modelo sugerido | Revisão humana? |
|---|---|---|---|
| **Resumo de reunião** | Extrai decisões, pendências e responsáveis do transcript | Haiku ou Sonnet | Sim, se a ata é formal |
| **Análise de contrato** | Resume termos e destaca cláusulas de risco | Opus (alto impacto) | **Sempre** — verificar datas, valores e cláusulas na fonte |
| **Redação de e-mail/proposta** | Rascunha em tom e formato da empresa | Sonnet | Sim, antes de enviar |
| **Pesquisa de mercado** | Sintetiza tendências com fontes | Opus | Verificar citações/URLs |
| **Classificação de tickets** | Categoriza volume alto rapidamente | Haiku | Amostragem por auditoria |
| **FAQ / atendimento interno** | Responde com base na base de conhecimento | Sonnet + Project com fontes | Sim, no conteúdo publicado |
| **Relatório gerencial** | Consolida dados em formato padrão | Sonnet | Sim, conferir números |
| **Rascunho criativo (campanhas)** | Gera opções de copy | Sonnet (temperatura maior para variação) | Alinhamento com brand |

**Quando NÃO usar Claude (cai em Governança):**
- Dados regulados sem anonimização
- Decisões de compliance/legal sem humano responsável
- Conteúdo enganoso, difamatório ou perigoso
- Criação de malware, armas ou conteúdo de dano

---

## 12. Erros Comuns de Prova

1. **Confiar em tom confiante** — "Claude parece certo e cita uma seção de lei específica" → verificar na fonte. Confiança ≠ precisão.
2. **Autoavaliação de confiança como validação** — pedir a Claude para avaliar a própria confiança **não valida nada**.
3. **URL anexada = verdadeiro** — a citação pode ser fabricada ou irrelevante; confirme que existe e sustenta a afirmação.
4. **Enviar dados regulados "porque é interno"** — o correto é **anonimizar antes**, não pedir "não retenha".
5. **Usar o modelo mais forte para tudo** — desperdício; case o modelo à tarefa (Haiku/Sonnet/Opus/Fable).
6. **Escolher modelo barato para tarefa complexa** — falhas em raciocínio multi-etapa custam mais no fim.
7. **Automatizar decisões de alto impacto sem humano** — workflow exige revisão humana onde há responsabilidade.
8. **Ignorar Project/instruções persistentes** — "como garantir consistência?" quase sempre → **Project com system instructions + knowledge files**.
9. **Pedir a Claude para "ser mais cuidadoso"** em vez de especificar — o conserto é **mais contexto/formato**, não pedir capricho.
10. **Recusar qualquer uso de IA por medo** — quando a anonimização permite, a tarefa **deve prosseguir** com segurança.

---

## 13. Estratégia de Prova

1. **Leia a última frase** da questão primeiro — o que está sendo pedido (a "melhor abordagem", "primeiro passo", "2 opções corretas")
2. **Identifique o tema** (validação, modelo, dados sensíveis, workflow, Project, troubleshooting)
3. **Aplique os padrões:** verificar antes de confiar · casar modelo à tarefa · anonimizar dados regulados · manter humano responsável · usar Project para consistência
4. **Em "selecione 2/3":** trate cada opção como **verdadeiro/falso independente** — ambas/três precisam estar certas
5. **Cuidado com absolutismos:** "sempre", "nunca", "use o modelo mais caro", "confie em Claude" raramente são corretos
6. **Cuidado com distratores "metade certos":** opções que começam bem e erram no final
7. **Gerencie o tempo:** 60 questões / 120 min = **2 min por questão** em média. Não trave em uma questão; marque, sinalize e volte
8. **Resultado:** aprovação em **720/1000** — a nota é escalada; foco em acertar os cenários óbvios (validação, dados sensíveis, modelo certo) e errar pouco nos de nuance

---

## 14. Recursos Oficiais de Estudo

| Recurso | Link | Observação |
|---|---|---|
| **Anthropic Academy (cursos gratuitos)** | https://anthropic.skilljar.com/ | **GRATUITO** — certificados de conclusão. Faça: Claude 101, AI Fluency, Prompt Engineering Fundamentals, Claude Platform 101 e o **Prep Course** oficial da CCAO-F |
| **Anthropic Learn** | https://www.anthropic.com/learn | Central de recursos de aprendizagem da Anthropic |
| **Partner Academy (preparação oficial)** | https://anthropic-partners.skilljar.com/ | Cursos de preparação por credencial (via Skilljar, abertos a todos) |
| **Exam Guide CCAO-F (v1.0)** | No Partner Academy | **O blueprint oficial** — pesos, objetivos e regras. Leia antes de tudo |
| **Pearson VUE — Claude Certification Program** | https://www.pearsonvue.com/us/en/anthropic.html | Agendamento da prova (online proctored ou centro de testes) |
| **Blog: 4 certificações (jul/2026)** | https://claude.com/blog/four-role-based-claude-certifications | Anúncio oficial do programa |
| **Docs oficiais — model overview** | https://platform.claude.com/docs/en/about-claude/models/overview | Modelos, context windows e pricing (fonte da tabela da seção 10) |
| **Docs — context windows** | https://platform.claude.com/docs/en/build-with-claude/context-windows | Detalhes de contexto (200k / 1M tokens) |
| **Docs — Anthropic Academy / prompt engineering** | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview | Guias oficiais de prompting |
| **Curso gratuito do GitHub** | https://github.com/anthropics/courses | Prompt Engineering Interactive Tutorial (mesmo material da Academy) |
| **Simulado deste repo** | `index.html` (25 questões) | Estilo CCAO-F com radar por domínio e gabarito |
| **Slides de revisão** | `estudo.html` | Apresentação de 16 slides |
| **Cola sheet** | `quickref.md` | Resumo de última hora |
| **Plano de estudos** | `plano-de-estudos.md` | Cronograma de 4 semanas |
| **Labs conceituais** | `labs/` | Scripts educacionais (modelos, prompts, ASL, cenários) |
| **Simulados da comunidade** | https://github.com/shourabhmodak/claude-certified-associate-exam-prep | Repo gratuito com questões e simulador |
| **Tutorials Dojo (sampler grátis)** | https://portal.tutorialsdojo.com/product/free-claude-certified-associate-foundations-ccao-f-practice-exams-sampler/ | Amostra gratuita de questões por domínio |

---

> **Bons estudos!** A CCAO-F é a porta de entrada das certificações Anthropic para perfis de negócio. Domine as **3 grandes ideias** — (1) verificar antes de confiar, (2) casar o modelo/técnica à tarefa, (3) proteger dados e manter humano responsável — e os 7 domínios ficam muito mais fáceis. O material oficial (Academy gratuita + Exam Guide) cobre ~90% do conteúdo; os simulados servem para treinar o formato.

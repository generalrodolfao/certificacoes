# Banco de Questões — Trilha Anthropic (Claude) de Certificações (Dados & IA)

> **Atualizado em 2026.** Questões de múltipla escolha (4 alternativas) cobrindo o Claude Certification Program (CCAO-F, CCDV-F, CCAR-F, CCAR-P), modelos Claude (Sonnet/Opus/Haiku), prompt engineering, tool use/agentes, RAG, contextos de 200k/1M tokens, MCP e segurança (ASL). Nível de dificuldade misto (fácil/médio/difícil), com cenários práticos de dados/IA. Fatos alinhados ao catálogo vigente em julho/2026.

---

## Questão 1 — Programa de certificação Anthropic 2026 (fácil)

**Pergunta:** Em 2026, a Anthropic estruturou seu programa de certificações de Claude. Quantas provas proctoradas existem em julho/2026, quais são e qual o custo médio?

- A) Uma única prova, a "Claude Certified Developer", custando US$ 99
- B) Duas provas, de nível Foundations e Professional, custando US$ 150 cada
- C) Quatro provas em 3 trilhas de função (Associate, Developer, Architect), com preços entre US$ 99 e US$ 175
- D) Cinco provas alinhadas aos níveis AWS (Foundational a Specialty), custando US$ 300

**Resposta:** C — Em julho/2026 o Claude Certification Program tem quatro provas: CCAO-F (US$ 99, Associate Foundations), CCDV-F (US$ 125, Developer Foundations), CCAR-F (US$ 125, Architect Foundations) e CCAR-P (US$ 175, Architect Professional). A primeira (CCAR-F) foi lançada em mar/2026 e as demais em jul/2026.

---

## Questão 2 — CCAO-F: para quem é a certificação (fácil)

**Pergunta:** Uma consultora de transformação digital, sem experiência em código, precisa comprovar competência prática em Claude para apoiar projetos de adoção de IA. Qual credencial Anthropic se encaixa melhor no perfil?

- A) Claude Certified Developer, Foundations (CCDV-F)
- B) Claude Certified Associate, Foundations (CCAO-F)
- C) Claude Certified Architect, Professional (CCAR-P)
- D) A certificação AWS AI Practitioner (AIF-C01)

**Resposta:** B — A CCAO-F é a credencial para perfis **não-técnicos** (PM, marketing, consultoria, operações): valida prompting prático, avaliação de outputs e uso responsável, sem exigir código. CCDV-F (A) e CCAR-P (C) exigem engenharia; a AIF-C01 (D) é de nuvem AWS, não de Claude.

---

## Questão 3 — CCDV-F: formato da prova (médio)

**Pergunta:** A respeito do formato da prova Claude Certified Developer, Foundations (CCDV-F), qual afirmação está correta?

- A) 60 questões, 90 minutos, nota de corte 800/1000, proctorada presencialmente
- B) 53 questões, 120 minutos, nota de aprovação 720/1000, entrega pela Pearson VUE (online proctorado ou centro de testes)
- C) 30 questões dissertativas, sem proctor, com certificado emitido pela Anthropic Academy
- D) 75 questões, 180 minutos, nota 700/1000, entregue pela Skilljar

**Resposta:** B — A CCDV-F tem **53 questões, 120 minutos**, aprovação em **720/1000** (escala 100–1.000) e é proctorada via Pearson VUE. A alternativa C confunde a prova com os certificados de conclusão gratuitos da Academy — que não são proctorados nem contam como certificação.

---

## Questão 4 — Validade e renovação (médio)

**Pergunta:** Você passou na CCAR-F e recebeu o badge no Credly. O que acontece com a validade da credencial segundo a política atual da Anthropic?

- A) Válida por 3 anos; renovação exige refazer a prova integralmente
- B) Válida por 12 meses; renovação no prazo é gratuita e sem proctor (assessment no Partner Academy)
- C) Válida por tempo indeterminado; não há renovação
- D) Válida por 6 meses; a renovação custa 50% da taxa da prova

**Resposta:** B — As certificações valem **12 meses** e a renovação dentro da janela é **gratuita, sem proctor**, via assessment no Partner Academy. Deixar expirar exige pagar a prova de novo. Certificações emitidas antes de 30/06/2026 tiveram a validade antiga de 6 meses estendida para 12.

---

## Questão 5 — Modelos Claude: Haiku para custo/velocidade (fácil)

**Pergunta:** Uma plataforma de atendimento processa milhões de mensagens curtas por dia e prioriza latência e custo por token sobre máxima capacidade de raciocínio. Qual modelo Claude é o mais indicado?

- A) Claude Opus 5
- B) Claude Sonnet 5
- C) Claude Haiku 4.5
- D) Qualquer um, pois o preço por token é idêntico

**Resposta:** C — O **Haiku 4.5** é o modelo mais rápido e barato da família (US$ 1/US$ 5 por milhão de tokens vs US$ 3/US$ 15 do Sonnet e US$ 5/US$ 25 do Opus), ideal para volume alto e baixa latência. Opus (A) é para raciocínio complexo/agentes; Sonnet (B) é o equilíbrio velocidade/inteligência para a maioria dos casos.

---

## Questão 6 — Modelos Claude: janelas de contexto (médio)

**Pergunta:** Em 2026, qual é a diferença de janela de contexto entre as gerações atuais dos modelos Claude?

- A) Todos os modelos têm exatamente 200k tokens
- B) Opus 5, Opus 4.6/4.7/4.8 e Sonnet 5/4.6 suportam 1M tokens; Sonnet 4.5 e Haiku 4.5 têm 200k tokens
- C) Opus tem 1M, Sonnet tem 512k e Haiku tem 100k
- D) Apenas o Opus 4.1 tem 1M; todos os demais têm 128k

**Resposta:** B — As gerações atuais (Opus 5, Opus 4.6+, Sonnet 5, Sonnet 4.6) têm janela de **1M de tokens**; **Sonnet 4.5 e Haiku 4.5** permanecem em **200k**. Em todos os modelos com 1M, um único request pode gerar até 128k tokens de saída (max_tokens).

---

## Questão 7 — Prompt engineering: system prompt e XML tags (médio)

**Pergunta:** Ao construir um sistema com o Claude para extrair dados estruturados de notas fiscais, qual prática de prompt engineering a Anthropic recomenda para melhorar confiabilidade e reduzir erros de formatação?

- A) Inserir tudo em um único parágrafo contínuo para economizar tokens
- B) Usar system prompt claro + delimitadores estruturados (ex.: tags XML) para separar instrução, contexto e formato de saída
- C) Aumentar a temperatura para gerar variações até acertar o formato
- D) Retreinar o modelo a cada novo layout de documento

**Resposta:** B — A Anthropic recomenda system prompts explícitos e **estruturação com tags XML** (ex.: `<instructions>`, `<context>`, `<output_format>`) para delimitar papéis e formatos. Aumentar temperatura (C) reduz determinismo; retreinar (D) é caro e desnecessário; parágrafo único (A) degrada instruções ambíguas.

---

## Questão 8 — Prompt engineering: few-shot vs zero-shot (fácil)

**Pergunta:** Em um prompt few-shot para o Claude, o que o usuário fornece e qual o objetivo?

- A) Apenas a instrução, sem exemplos; o modelo descobre o padrão
- B) Alguns exemplos de entrada-saída desejada para o modelo seguir o padrão sem retreinar
- C) Dados rotulados em quantidade suficiente para um fine-tuning completo
- D) O código-fonte dos pesos do modelo para ajuste manual

**Resposta:** B — **Few-shot** injeta um pequeno conjunto de exemplos (input → output esperado) no próprio prompt, guiando o modelo a imitar o padrão **sem atualização de pesos**. Zero-shot (A) não usa exemplos; (C) descreve fine-tuning; (D) é tecnicamente inviável.

---

## Questão 9 — Tool use / function calling (médio)

**Pergunta:** Você construiu um assistente que consulta um banco de clientes via API. Com tool use (function calling) na Messages API, qual é o fluxo correto de uma iteração completa?

- A) Enviar o prompt → receber texto final → encerrar, sem chamada externa
- B) Enviar o prompt com a definição da tool → o modelo responde com tool_use → executar a chamada externa → enviar tool_result de volta → o modelo gera a resposta final
- C) Enviar o prompt → o modelo executa diretamente a API externa → retorna o resultado
- D) Treinar o modelo com os dados do banco antes de chamar qualquer função

**Resposta:** B — No loop de tool use, o modelo **solicita** a chamada (retorna `tool_use` com input), o **aplicativo executa** a função externa, devolve o resultado como `tool_result` e o modelo então produz a resposta final (em uma segunda iteração da API). O modelo não executa código externo diretamente (C).

---

## Questão 10 — Agentes: Claude Agent SDK (difícil)

**Pergunta:** Uma equipe quer construir agentes autônomos que rodam tarefas longas, chamam múltiplas ferramentas, gerenciam memória entre sessões e controlam permissões por ferramenta — a mesma infraestrutura que move o Claude Code. Qual stack a Anthropic disponibiliza para isso?

- A) Apenas prompts gigantes no console do Claude.ai
- B) O Claude Agent SDK, que dá memória, sistema de permissões e orquestração de subagentes
- C) Fine-tuning de um modelo dedicado para cada agente
- D) Um pipeline estático de prompts no Bedrock, sem ferramentas

**Resposta:** B — O **Claude Agent SDK** é a infraestrutura de agentes da Anthropic (memória entre tarefas longas, permissões balanceando autonomia e controle, coordenação de subagentes). É o mesmo motor por trás do Claude Code e cai nas provas CCAR-F/CCAR-P. (A) e (D) não entregam agentes com ferramentas; (C) é caro e desnecessário.

---

## Questão 11 — RAG: quando usar vs fine-tuning (médio)

**Pergunta:** Uma empresa quer que um assistente responda com base em milhares de políticas internas que mudam semanalmente, citando as fontes. Qual abordagem com Claude é a mais adequada?

- A) Fine-tuning do modelo com as políticas a cada atualização
- B) RAG: embeddings dos documentos + recuperação vetorial + injeção dos trechos no contexto, sem retreinar
- C) Enviar todos os documentos inteiros em todo request
- D) Depender apenas do conhecimento de treino do modelo

**Resposta:** B — **RAG** recupera trechos relevantes (via embeddings/consulta vetorial) e os injeta no contexto — ideal para conteúdo dinâmico e citações, sem custo de retreino. Fine-tuning (A) não acompanha atualização semanal e é caro; (C) estoura contexto/custo; (D) gera alucinação sem base nos documentos atuais.

---

## Questão 12 — MCP (Model Context Protocol) (médio)

**Pergunta:** O que é o Model Context Protocol (MCP) e por que ele importa para quem constrói com Claude?

- A) Um formato de prompt criado para a API da Anthropic
- B) Um protocolo aberto que padroniza como modelos de IA se conectam a ferramentas e fontes de dados externas (servidores MCP), facilitando integrações reutilizáveis
- C) Um framework de deploy de modelos na nuvem
- D) Um benchmark para medir qualidade de respostas de LLMs

**Resposta:** B — O **MCP** é um padrão aberto que define uma interface comum entre aplicações de IA e ferramentas/dados externos (servidores MCP), permitindo que um mesmo conector sirva a vários sistemas — a Anthropic o popularizou e ele é cobrado nas provas CCDV-F/CCAR-F. Não é formato de prompt (A), deploy (C) nem benchmark (D).

---

## Questão 13 — Segurança: AI Safety Levels (ASL) (difícil)

**Pergunta:** Sobre o framework de segurança da Anthropic, o Responsible Scaling Policy (RSP) e os AI Safety Levels (ASL), qual afirmação está correta?

- A) ASL é um selo de qualidade cobrado nos exames, sem relação com modelos
- B) O ASL define padrões de segurança e deploy proporcionais à capacidade do modelo; o Claude Opus 4 foi o primeiro lançado sob o padrão ASL-3 (com Constitutional Classifiers e controles de segurança de pesos)
- C) Todos os modelos Claude rodam no ASL-4 desde 2024
- D) ASL é um padrão de criptografia de dados do Claude API

**Resposta:** B — O **ASL** (modelado nos BSL de biossegurança) define padrões de segurança/deploy por nível de capacidade. O **Claude Opus 4** (maio/2025) foi o primeiro modelo lançado sob o **ASL-3**, com Constitutional Classifiers (monitoramento de inputs/outputs contra jailbreaks universais) e mais de 100 controles de proteção de pesos. Sonnet 4 ficou no ASL-2. Em 2026 o RSP segue evoluindo (v3.x), sempre reavaliando os limites.

---

## Questão 14 — Claude no portfólio de nuvens (difícil)

**Pergunta:** Um time já certificado em AWS e Azure quer adicionar proficiência profunda em LLM/agentes ao portfólio, usando Claude em produção. Como a certificação Anthropic se posiciona frente às certificações de nuvem?

- A) Substitui a AWS AI Practitioner (AIF-C01) — quem tem a certificação Anthropic não precisa de nuvem
- B) É incompatível com nuvem: Claude só existe na API própria da Anthropic
- C) Complementa: Claude está disponível no Amazon Bedrock, Google Vertex AI e Microsoft Foundry; a certificação Anthropic testa proficiência profunda no modelo (API, tool use, MCP, agentes), camada que as certs de nuvem cobrem apenas superficialmente
- D) A certificação Anthropic cobre infra de nuvem, substituindo CCSP e SAA-C03

**Resposta:** C — Claude é distribuído também via **Bedrock, Vertex AI e Microsoft Foundry**, então a certificação Anthropic é a camada de **"modelo-native"** sobre a nuvem: foca API, tool use, MCP, Agent SDK e agentes. Não substitui cert de nuvem (que cobre infra, IAM, rede, MLOps), mas a complementa — ordem recomendada: cloud primeiro (fundação), Anthropic depois (especialização em LLM/agentes).

---

*Fonte: claude.com/blog/four-role-based-claude-certifications, anthropic.com/news (Claude Partner Network, Services Track, RSP v3.x, ASL-3), Exam Guides v1.0 (CCAO-F/CCDV-F/CCAR-F/CCAR-P), Pearson VUE, platform.claude.com/docs (modelos, context windows, pricing), Anthropic Academy. Verifique sempre o Exam Guide oficial antes de agendar.*

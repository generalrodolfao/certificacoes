# Lab 2 — Estratégia GenAI para Negócio (Domínio 4: Estratégia, ~15%)

Objetivo: treinar a decisão de **negócio** — identificar problema, definir
métricas, escolher a abordagem mais adequada (custo × valor) e estruturar
governança. A prova cobra exatamente esse raciocínio de "decisor".

**Como usar:** responda por escrito em um caderno/arquivo e confira o gabarito
no fim. Não há resposta única "de código" — o que vale é o raciocínio gerencial.

---

## Exercício 1 — Priorize com métricas

Uma seguradora quer usar GenAI. Três ideias em análise:

- **A.** Chatbot de atendimento grounded nas apólices (reduzir tempo de
  atendimento e retrabalho).
- **B.** Geração de resumos de sinistros para os peritos (acelerar análise).
- **C.** Criação de material de marketing com tom da marca (agilizar campanhas).

1. Qual é a **pergunta de negócio** que deveria guiar a escolha da ideia?
2. Proponha **uma métrica de sucesso** para cada ideia.
3. Qual delas você pilotaria **primeiro** e por quê? (Considere custo, risco e
   valor.)

## Exercício 2 — Custo × abordagem

O CTO quer "o melhor modelo disponível para tudo". O CFO discorda por causa do
custo. Como resolver usando a lógica dos modelos Gemini?

1. Que critérios você usaria para escolher entre **Flash** e **Pro** por caso de uso?
2. Por que começar pela abordagem **mais simples/gerenciada** (prompt
   engineering) antes de fine-tuning?
3. O que entra no cálculo de **ROI** além do custo de tokens?

## Exercício 3 — Governança desde o início

A empresa vai lançar um assistente interno de RH que responde sobre políticas
de benefícios. Antes do piloto:

1. Quais **riscos** você lista (pelo menos 4)? (Pense em viés, dados
   sensíveis, alucinação, segurança.)
2. Como os **6 princípios do SAIF** (Secure AI Framework) se aplicam aqui?
3. Quem precisa estar envolvido além do time de tecnologia (áreas funcionais)?

## Exercício 4 — Pílulas de decisão (múltipla escolha)

1. Uma varejista quer responder perguntas sobre os **próprios manuais** de
   produto. A melhor estratégia é:
   - a) Fine-tuning do modelo com os manuais
   - b) RAG/grounding com a base de manuais
   - c) Aumentar a janela de contexto ao máximo
   - d) Usar somente prompt engineering

2. O comitê pede "consistência nas respostas regulatórias" — o ajuste mais
   direto no prompt é:
   - a) Aumentar a temperature
   - b) Diminuir a temperature e grounding nas regras oficiais
   - c) Few-shot com casos inventados
   - d) Trocar para um modelo de imagem

3. O orçamento está apertado e o volume de chamadas é alto. A decisão
   alinhada à estratégia Google é:
   - a) Sempre usar o modelo Pro maior
   - b) Modelos Flash + grounding + cache para reduzir custo
   - c) Criar uma GPU própria na empresa
   - d) Abolir avaliação humana de qualidade

4. Sobre o **ciclo de adoção**, qual sequência está correta?
   - a) Escala → piloto → governança → problema
   - b) Problema → métricas → abordagem → governança → piloto → escala
   - c) Modelo → dados → governança → escala
   - d) Governança só no fim, depois do lançamento

---

## Gabarito comentado

### Exercício 1
1. A pergunta-guia: **"Qual problema de negócio isso resolve e como medimos o
   valor?"** — antes de falar de modelo, definir o impacto.
2. Exemplos: A → tempo médio de atendimento (−30%) e NPS; B → tempo de
   análise de sinistro (dias → horas); C → tempo de produção de campanha.
3. **A** costuma ser o melhor piloto: alto valor percebido, risco controlado
   (é grounded em apólices), e mede claramente ROI. Decisão válida depende de
   dados disponíveis e orçamento — o ponto é **justificar com métrica**.

### Exercício 2
1. **Flash**: volume alto, custo crítico, tarefas de média complexidade.
   **Pro 2.5**: raciocínio profundo (código, análise complexa). Use o modelo
   **suficiente** para a tarefa, não o maior disponível.
2. Prompt engineering é barato, rápido e não mexe nos pesos; resolve a maioria
   dos casos. Fine-tuning só quando o prompt não basta (tom/estilo/domínio
   específicos) e custa mais para construir e manter.
3. ROI = benefício ÷ custo total: tokens, avaliação humana (quality), infra,
   governança/conformidade e tempo de manutenção — não só o preço da API.

### Exercício 3
1. Riscos: alucinação sobre política, **PII/dados sensíveis** dos funcionários,
   viés nas decisões, injeção de prompt, vazamento via contexto, conformidade
   (LGPD).
2. SAIF: (1) proteger o ambiente/base; (2) monitorar detecção de respostas
   erradas; (3) automatizar defesas/red team; (4) controles da plataforma
   (acesso, logs); (5) adaptar aos riscos de IA (grounding em políticas
   aprovadas, avaliação de groundedness); (6) contextualizar riscos ao negócio
   de RH.
3. RH (dono do processo), Jurídico/Compliance, Segurança da Informação e
   Comunicação — não apenas o time de dados.

### Exercício 4
1. **b)** RAG/grounding com a base de manuais — conversar com corpus próprio
   sem re-treinar.
2. **b)** Temperature baixa (consistência) + grounding nas regras oficiais.
3. **b)** Flash + grounding + cache controlam custo mantendo qualidade — é a
   estratégia "cost-effective" que a prova valoriza.
4. **b)** Problema → métricas → abordagem → governança → piloto → escala.

# Google Cloud Generative AI Leader — Quick Reference (Cola Sheet)

**Google Cloud Certified: Generative AI Leader** — Foundational, sem pré-requisito, **sem código** (prova de estratégia/negócio)
Aprovação: **~70%** (não divulgada oficialmente) | Duração: **90 min** | **50–60 questões** | Custo: **US$ 99** | Validade: **3 anos** (renewal exam)
Idiomas: **EN · JA · ES (Latam) · PT-BR** | Entrega: online proctorada (Pearson OnVUE) ou centro de testes
Esforço: **10–20h** | Treino oficial **GRÁTIS** no Cloud Skills Boost (~7–8h): https://www.cloudskillsboost.google/paths/1951

---

## 1. Domínios e Pesos

| Domínio | Peso |
|---------|------|
| **1. Fundamentos de IA Generativa** | ~30% |
| **2. Ofertas de GenAI do Google Cloud** | ~35% |
| **3. Técnicas para Melhorar a Saída dos Modelos** | ~20% |
| **4. Estratégias de Negócio para Soluções GenAI** | ~15% |

D2 + D1 = **65% da prova**. Tipos: múltipla escolha (1 ou mais respostas), cenários de negócio.

> ⚠️ Regra de ouro: identifique o **problema exato** do enunciado (alucinação, dados próprios, custo, privacidade, consistência, atendimento) e escolha a opção **mais gerenciada, responsável e cost-effective** — estilo "Google-like".

---

## 2. Hierarquia (memorize)

```
IA → ML → Deep Learning → GenAI → Foundation Models
   ├── LLMs (texto): Gemini, Gemma
   ├── Multimodal (texto+imagem+áudio+vídeo): Gemini
   └── Difusão (imagem/vídeo): Imagen, Veo
```

- **LLM é SUBSET de foundation model.**
- ML discriminativo = classifica; GenAI = gera conteúdo novo.

**5 camadas do cenário GenAI:**
```
Applications → Agents → Platforms → Models → Infrastructure
(Gemini app, NotebookLM, Workspace) → (agentes de conversa) → (Agent Platform, Model Garden) → (Gemini, Gemma, Imagen, Veo) → (TPU, GPU, datacenters)
```

---

## 3. Conceitos-chave

| Termo | O que é |
|---|---|
| **Token** | Unidade de texto; custo e contexto medidos em tokens |
| **Context window** | Limite de entrada por chamada (Gemini 1.5/2.5: **1M tokens**) |
| **Temperature** | **Baixa = consistente/factual** · **Alta = criativo/variado** |
| **Embedding** | Vetor de significado → busca semântica / RAG |
| **Alucinação** | Saída falsa e confiante → mitigar com **grounding/RAG** |
| **Knowledge cutoff** | Modelo não sabe eventos recentes → **grounding** |
| **Zero-shot / Few-shot** | Sem exemplos / com exemplos no prompt |
| **Chain-of-thought** | "Pense passo a passo" → melhora raciocínio |
| **Prompt tuning** | Ajusta só "soft prompts" — mais barato que fine-tuning |
| **Grounding** | Ancorar em fontes confiáveis (dados, Google Search) |
| **RAG** | Recupera trechos relevantes e injeta no prompt |
| **Fine-tuning** | Treina mais o modelo (mexe nos pesos) — tom/estilo/domínio |
| **Agente** | Modelo + ferramentas + dados → executa tarefas (raciocina, age, observa) |
| **ReAct** | Reason + Act: raciocinar, usar tool, observar, repetir |
| **AutoML** | Treinar modelo **sem código** |
| **Supervisionado / não sup. / RL** | Rotulado / padrões / recompensa (RLHF) |

---

## 4. As 4 "ferramentas de correção" — NÃO confunda

| Ferramenta | Quando usar | Mexe nos pesos? |
|---|---|---|
| **Prompt engineering** | Sempre; primeiro passo | ❌ |
| **Grounding** | Precisão, fatos recentes, menos alucinação | ❌ |
| **RAG** | Conversar com **corpus próprio** (docs, manuais) | ❌ |
| **Fine-tuning** | Adaptar **tom/estilo/formato** do negócio | ✅ |

> 🎯 "responder sobre meus documentos" → **RAG/grounding** (NUNCA fine-tuning). "tom/estilo do negócio" → prompt/fine-tuning. "consistentes" → temperature baixa.

---

## 5. "Job" dos produtos Google (D2 = 35% — DECORE)

| Cenário | Produto |
|---|---|
| IA pronta para escrever/resumir/pesquisar | **Gemini app / Advanced** |
| IA dentro de Gmail, Docs, Meet | **Gemini for Workspace** |
| IA grounded nos SEUS documentos | **NotebookLM** |
| Escolher/testar/implatar modelos | **Model Garden** |
| Playground de prompts | **Agent Studio** (ex-Vertex AI Studio) |
| Busca empresarial grounded | **Agent Search** (ex-Vertex AI Search) |
| Chatbot/agente de conversa sem código | **Conversational Agents** |
| Assistir agente humano de call center | **Agent Assist** |
| Insights de conversas | **Conversational Insights** |
| Plataforma unificada de GenAI+agentes | **Agent Platform** (ex-Vertex AI) |
| Treinar sem código | **Agent Platform AutoML** |
| Conectar dados privados ao LLM | **RAG Engine** |
| Busca de embeddings | **Vector Search** |
| Imagem / vídeo | **Imagen / Veo** |
| Modelos abertos | **Gemma** |
| Analytics/dados que alimentam IA | **BigQuery** |
| Fala/texto/tradução | **Speech-to-Text / Text-to-Speech / Translation** |

> ⚠️ **Next '26:** **Vertex AI → Gemini Enterprise Agent Platform** ("Agent Platform"). Nomes mudaram, o "job" é o mesmo.

---

## 6. Modelos Gemini (2.x) — como escolher

| Modelo | Perfil | Use quando |
|---|---|---|
| **1.5 Flash** | Rápido/barato, 1M ctx | Largura de escala, custo |
| **1.5 Pro** | Equilíbrio | Tarefas gerais |
| **2.0 Flash** | Nativo p/ ferramentas/agentes | Agentes, function calling, tempo real |
| **2.5 Pro** | Raciocínio profundo ("thinking") | Código, matemática, análise complexa |
| **2.5 Flash** | Rápido com thinking opcional | Custo baixo + qualidade, agentes |
| **3.x (2026)** | Sucessor, via Model Garden | Modelos mais recentes (Agent Platform) |

**Lógica:** tarefa simples/custo alto → **Flash** · raciocínio complexo → **Pro (2.5)** · agentes/tools → **Flash 2.x**.

---

## 7. Responsible AI + SAIF

**Google AI Principles (7):** socialmente benéfica · sem viés injusto · segura · responsável · privacidade por design · excelência científica · usos alinhados.

**SAIF (Google Secure AI Framework) — 6 princípios:**
1. Expandir fundamentos fortes de segurança
2. Estender detecção e resposta (monitorar IA)
3. Automatizar defesas
4. Harmonizar controles de plataforma
5. Adaptar controles aos riscos da IA (injeção de prompt, vazamento)
6. Contextualizar riscos para o negócio

**Riscos:** viés · alucinação · injeção de prompt · privacidade/PII · usos nocivos · soberania de dados.

> 🎯 dados sensíveis → privacidade + controle de acesso · respostas erradas → avaliação de groundedness + RAG · preconceito → fairness.

---

## 8. Estratégia de negócio (D4)

**Passos:** 1) problema de negócio → 2) métricas de sucesso → 3) modelo/abordagem (do mais barato ao mais caro) → 4) governança desde o início → 5) piloto/avaliação → 6) escala com monitoramento.

- **ROI** = benefício ÷ custo total (tokens, avaliação humana, governança, infra).
- **Custo:** contexto grande, modelo maior, fine-tuning = mais caro. Modelos **Flash** = mais barato/rápido.
- **Mudança:** treinar pessoas, patrocinador executivo, métricas claras.
- **Nunca:** pular responsible AI "para ir rápido".

---

## 9. Palavra-chave → Resposta

| Enunciado fala de… | Resposta |
|---|---|
| Alucinação / documentos internos | **Grounding / RAG** |
| Dados próprios (PDFs, manuais, base) | **RAG / Agent Search / NotebookLM** |
| Tom/estilo do negócio | **Prompt → Fine-tuning** |
| Fatos recentes | **Grounding** |
| Consistência / factual | **Temperature baixa** |
| Criatividade | **Temperature alta** |
| Chatbot sem código | **Conversational Agents** |
| Produtividade do agente humano | **Agent Assist** |
| Busca empresarial grounded | **Agent Search** |
| Escolher modelo | **Model Garden** |
| Treinar sem programar | **AutoML** |
| Imagens / vídeos | **Imagen / Veo** |
| Open-source | **Gemma** |
| IA em Gmail/Docs | **Gemini for Workspace** |
| IA nos meus documentos | **NotebookLM** |
| Segurança da IA | **SAIF / plataforma** |
| Dados sensíveis | **Privacidade / controle de acesso** |
| Menor custo/tempo | **Solução gerenciada/pre-built** |

---

## 10. Erros Comuns (não caia nesses)

1. **RAG × fine-tuning** — RAG injeta contexto (não muda pesos); fine-tuning treina. Dados próprios → RAG.
2. **LLM = foundation model?** ✗ — LLM é subset (só texto).
3. **Trocar Model Garden × Agent Studio × Agent Search × Conversational Agents.**
4. **Temperature invertida** — baixa = consistente; alta = criativo.
5. **Ignorar responsible AI** — cai em todos os domínios.
6. **Achar que exige código** — é prova de decisão de negócio.
7. **Modelo maior "sempre"** — custo/latência importam (Flash vs Pro).
8. **Esquecer o knowledge cutoff** — grounding resolve.
9. **Subestimar D2 (35%)** — decore os nomes dos produtos (Next '26).
10. **Não treinar com as sample questions oficiais.**

**Estratégia de prova:** leia a última frase → identifique o problema → elimine o que resolve problema errado → cuidado com absolutos (NEVER/ALWAYS) e "treinar do zero" → <2 min/questão → revise as em branco.

---

## 11. Recursos Rápidos

| Recurso | Link |
|---|---|
| Página do exame | https://cloud.google.com/learn/certification/generative-ai-leader |
| Exam Guide (PDF) | https://services.google.com/fh/files/misc/generative_ai_leader_exam_guide_english.pdf |
| Study Guide (PDF) | https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf |
| **Learning Path GRÁTIS (~7–8h)** | https://www.cloudskillsboost.google/paths/1951 |
| **Sample Questions oficiais** | https://forms.gle/soztS7Q74AXBncATA |
| Simulado deste repo | `index.html` (25 questões) |
| Slides de revisão | `estudo.html` |
| Labs educacionais | `labs/` |

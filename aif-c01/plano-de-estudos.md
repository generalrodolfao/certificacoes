# AWS AI Practitioner AIF-C01

**Status:** Certificação Foundational (ativa) — porta de entrada para IA na AWS
**Nível:** Foundational (não exige experiência prévia; recomendado até 6 meses de exposição a IA/ML na AWS)
**Pré-requisitos:** Nenhum. CLF-C02 recomendado (não obrigatório) — padrão da trilha do time
**Esforço estimado (trilha do time):** **50–70 h** (este plano condensa ~40 h em 4 semanas; estenda a Semana 4 se precisar)
**Tempo de prova:** 90 minutos | **Custo:** US$ 100 | **Validade:** 3 anos
**Idioma:** Disponível em **português (Brasil)** — exame AIF-C01 é oferecido em PT-BR

---

## 1. Metas

1. Dominar os 5 domínios com foco em **Aplicações de Foundation Models (28%)** e **Fundamentos de GenAI (24%)** — juntos somam **52% da prova**
2. Acumular **~40 horas de estudo** em 4 semanas (~10h/semana)
3. Manter **nota ≥ 750** nos simulados (acima do corte de 700/1000) antes de agendar
4. Concluir **2+ simulados completos** (65 questões, 90 min) em condições reais de prova
5. Fixar o que mais cai: **Bedrock, RAG × fine-tuning, prompt engineering, parâmetros de inferência, guardrails e IA responsável**

> **Dados oficiais da prova (verificados 2026):** 65 questões (50 valem nota + 15 não pontuadas) · nota de corte **700/1000** (escala 100–1000, compensatória) · 90 min · 5 domínios · US$ 100 · 3 anos de validade.

---

## 2. Cronograma (4 semanas · ~10h/semana · ~40h total)

| Semana | Foco | Recursos | Entregável |
|--------|------|----------|------------|
| **1** | Fundamentos de IA/ML (20%) + Fundamentos de GenAI (24%) — conceitos | `material-de-estudo.md` (seções 2–3) + Skill Builder Exam Prep AIF-C01 + curso PT-BR | Resumo de 1 página: hierarquia IA/ML/DL/GenAI, tokens/embeddings, limitações da GenAI |
| **2** | GenAI a fundo (24%) + **Aplicações de Foundation Models (28%)** — parte 1 | `material-de-estudo.md` (seções 3–4) + `quickref.md` (seções 2–5) + labs `bedrock-listing.py`, `prompt-comparison.py` | Tabela RAG × fine-tuning × prompt + parâmetros de inferência decorados |
| **3** | Foundation Models — parte 2 (RAG, Knowledge Bases, agentes, avaliação) + **1º simulado** | `material-de-estudo.md` (seção 4) + labs `rag-concepts.py` + `index.html` (30 questões) | **1º simulado completo** com nota ≥ 70% + mapa dos erros |
| **4** | IA Responsável (14%) + Segurança/Governança (14%) + simulados + revisão | `material-de-estudo.md` (seções 5–6, 8) + labs `responsible-ai.py`, `ai-services-map.py` + simulados externos | **2+ simulados completos** com nota ≥ 750/1000 + plano de revisão dos erros |

**Distribuição semanal sugerida:** ~6h teoria + ~3h prática/revisão + ~1h flashcards. Reserve a Semana 4 para **simulados cronometrados** — simule 90 min sem pausa. Se estiver abaixo de 70% no simulado, estenda o plano em 1 semana (total 50–70h, alinhado à trilha).

---

## 3. Playlists e Cursos

### 3.1 Cursos gratuitos em português (YouTube)

| Curso | Canal | Idioma | Observação |
|-------|-------|--------|------------|
| [AIF-C01 (JeanDBS) — YouTube](https://www.youtube.com/watch?v=o6t2AmOyw9o&list=PLK2b5y9F1DqYUkx8BUfLmf39KA6vb1dWd) | Jean DBS | PT-BR | Playlist gratuita com conteúdos da prova e dicas — bom curso complementar |
| [Guia do Exame AIF-C01 (AWS Brasil)](https://www.youtube.com/watch?v=k-xoAG06V1k) | AWS/Canais PT-BR | PT-BR | Visão geral do guia oficial e do que cai na prova |
| Canal AWS Brasil | [@awsbrasil](https://www.youtube.com/@awsbrasil) | PT-BR | Canal oficial da AWS em português — webinars e IA generativa |

> 💡 **Pago em PT-BR (opcional):** Udemy — "Certificação AWS AI Practitioner AIF-C01 e Conteúdo Plus AI" (Marlon Anesi), atualizado 2026, com simulados e flashcards. Use como reforço, não como fonte primária.

### 3.2 Cursos oficiais AWS

| Recurso | Link | Observação |
|---------|------|------------|
| **Skill Builder — Exam Prep Plan AIF-C01** | https://skillbuilder.aws/category/exam-prep/ai-practitioner-AIF-C01 | Plano oficial em 4 etapas: Question Set → cursos → flashcards → Official Practice Exam |
| **Exam Prep Plan em PT-BR** | https://skillbuilder.aws/learning-plan/3NRN71QZR2/ | Versão do plano em português |
| **Official Practice Question Set (BenchPrep)** | https://awscertificationpractice.benchprep.com/app/aws-certified-ai-practitioner-official-practice-question-set-aif-c01-v2 | 20 questões oficiais (também em PT-BR) |
| **Exam Guide (HTML oficial)** | https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/ai-practitioner-01.html | Fonte da verdade dos tópicos cobrados |
| **Exam Guide (PDF oficial)** | https://d1.awsstatic.com/training-and-certification/docs-ai-practitioner/AWS-Certified-AI-Practitioner_Exam-Guide.pdf | Mesmo conteúdo em PDF |
| **AWS Skill Builder (geral)** | https://skillbuilder.aws/ | Cursos gratuitos e pagos de IA/ML |

> 💡 **Estratégia de conteúdo:** use **1 curso principal** (Skill Builder Exam Prep) do início ao fim + `material-de-estudo.md` como referência. Não assista 3 cursos paralelos — isso dispersa.

---

## 4. Simulados (avaliar antes de agendar)

| Fonte | Link | Observação |
|-------|------|------------|
| **Simulado deste repo** | `index.html` (30 questões) | Primeiro simulado da Semana 3 para diagnóstico |
| **Tutorials Dojo AIF-C01** | https://portal.tutorialsdojo.com/courses/aws-certified-ai-practitioner-practice-exams-aif-c01-2024/ | Referência da comunidade — explicações detalhadas, modo cronometrado |
| **Whizlabs AIF-C01** | https://www.whizlabs.com/aws-certified-ai-practitioner | 250+ questões + 15+ labs hands-on |
| **Official Practice Question Set (BenchPrep)** | https://awscertificationpractice.benchprep.com/app/aws-certified-ai-practitioner-official-practice-question-set-aif-c01-v2 | Questões oficiais da própria AWS |
| **AWS Certification Official Practice Exam (Skill Builder)** | https://skillbuilder.aws/ | Simulado oficial pago (~US$ 29) no plano Enhanced |

**Critérios de aprovação nos simulados:** ≥ 750/1000 (70%+) de forma consistente em **2 simulados seguidos** antes de agendar a prova real. Errou? Revise o tópico no `material-de-estudo.md` no mesmo dia — entenda o **porquê** de cada resposta, não decore.

---

## 5. Agendamento da Prova (Pearson VUE)

- **Prova em PT-BR disponível** — ao agendar, selecione "Português (Brasil)" como idioma do exame
- **Formato:** online proctored (em casa) ou presencial em centro de testes Pearson VUE
- **Agendamento:** https://aws.amazon.com/certification/certification-exams/
- **Custo:** US$ 100
- **Validade:** 3 anos; renovada automaticamente ao passar na **MLA-C01**
- **Retake:** se reprovar, aguarde **14 dias** e pague novamente (US$ 100)
- **Antes de agendar:** documento de identidade com foto válido e nome idêntico ao cadastro da conta AWS Certification
- **Na prova online:** ambiente silencioso, mesa limpa, câmera ligada, sem outros monitores — o proctor monitora ao vivo
- **Resultado:** nota divulgada ao final da prova (escala 100–1000; corte 700)

---

## 6. Checklist Final (24–48h antes da prova)

- [ ] Fez 2+ simulados completos com nota **≥ 750** (65 questões, 90 min)
- [ ] Consegue explicar **IA vs ML vs Deep Learning vs GenAI** e a hierarquia entre eles
- [ ] Sabe o que é **token, embedding, context window, chunking** e o custo por token
- [ ] Tabela **RAG × fine-tuning × prompt engineering** na ponta da língua (quando usar cada um)
- [ ] Parâmetros de inferência decorados: **temperature, top-p, top-k, max tokens**
- [ ] Sabe aplicar **Bedrock** (Knowledge Bases, Agents, Guardrails, Model Evaluation) nos cenários
- [ ] Diferencia **Transcribe, Polly, Translate, Comprehend, Rekognition, Lex, Textract, Kendra, Personalize**
- [ ] Ferramentas de IA responsável: **Clarify, A2I, Model Monitor, Model Cards, Guardrails**
- [ ] Segurança: **IAM, KMS, Macie, CloudTrail, Config, Artifact** e proteção contra **prompt injection**
- [ ] Domina as **limitações da GenAI** (alucinação, não determinismo, interpretabilidade)
- [ ] Palavra-chave→serviço da `quickref.md` seção 10 revisada
- [ ] Documento com foto válido + nome idêntico ao cadastro
- [ ] **Prova marcada em PT-BR** e ambiente (online) ou deslocamento (presencial) confirmado
- [ ] Descansou bem na véspera e chegou 15 min antes

**Estratégia no dia:** leia a última frase da questão primeiro → identifique a palavra-chave → elimine opções que resolvem problema errado → cuidado com NEVER/ALWAYS/ONLY → responda TODAS (sem penalidade por chute) → revise as não respondidas no tempo restante.

---

## 7. Recursos Oficiais

| Recurso | Link |
|---------|------|
| Página do exame AIF-C01 | https://aws.amazon.com/certification/certified-ai-practitioner/ |
| Exam Guide (HTML) | https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/ai-practitioner-01.html |
| Exam Guide (PDF) | https://d1.awsstatic.com/training-and-certification/docs-ai-practitioner/AWS-Certified-AI-Practitioner_Exam-Guide.pdf |
| Skill Builder | https://skillbuilder.aws/ |
| Documentação Bedrock | https://docs.aws.amazon.com/bedrock |
| Documentação SageMaker | https://docs.aws.amazon.com/sagemaker |
| Responsible AI AWS | https://aws.amazon.com/machine-learning/responsible-ai/ |
| Trilha AWS do time | https://github.com/rodolfoov/certificacoes/blob/main/trilhas/trilha-aws.md |
| Simulado deste repo | `index.html` (30 questões) |
| Apresentação de revisão | `estudo.html` |
| Cola sheet de prova | `quickref.md` |
| Laboratórios | `labs/` |

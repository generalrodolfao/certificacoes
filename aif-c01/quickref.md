# AWS AIF-C01 Quick Reference — Cola Sheet

**AWS Certified AI Practitioner (AIF-C01)** — Foundational, sem pré-requisito (recomendado até 6 meses com IA/ML na AWS)
Aprovação: **700/1000** (escala 100–1000, compensatória) | Duração: **90 min** | **65 questões** (50 valem nota + 15 não pontuadas)
Custo: **US$ 100** | Validade: **3 anos** (renovada ao passar na MLA-C01) | **PT-BR disponível**

---

## 1. Domínios e Pesos (cai na prova)

| Domínio | Peso |
|---------|------|
| **1. Fundamentos de IA e ML** | 20% |
| **2. Fundamentos de IA Generativa** | 24% |
| **3. Aplicações de Foundation Models** | 28% |
| **4. Diretrizes para IA Responsável** | 14% |
| **5. Segurança, Conformidade e Governança para IA** | 14% |

GenAI (D2 + D3) = **52% da prova**. Tipos de questão: múltipla escolha, múltiplas respostas, ordenação, associação (matching).

> ⚠️ Regra de ouro: identifique a **palavra-chave** do cenário (custo, latência, compliance, privacidade, dados que mudam) e escolha a opção mais barata/simples que resolve **só** esse problema.

---

## 2. Terminologia (memorize)

```
IA ⊃ ML ⊃ Deep Learning ⊃ GenAI
```

| Termo | Definição |
|---|---|
| **LLM** | Modelo de linguagem baseado em **transformers**, bilhões de parâmetros |
| **Token** | Unidade mínima de texto — custo é cobrado por token (entrada + saída) |
| **Embedding** | Vetor numérico que representa a **semântica** de um texto |
| **Vector DB** | Armazena/busca embeddings por similaridade (OpenSearch, Aurora, Neptune, RDS-PG) |
| **Context window** | Máx. de tokens que o modelo considera na entrada |
| **Chunking** | Divisão de documentos grandes em pedaços |
| **FM (Foundation Model)** | Modelo grande pré-treinado, reutilizável/customizável |
| **Multimodal** | Processa texto + imagem + áudio + vídeo |
| **Diffusion model** | Gera imagens a partir de ruído |
| **Alucinação** | Saída plausível mas **falsa** (limitação clássica) |
| **Não determinismo** | Mesma entrada pode gerar saídas diferentes |

**Limitações da GenAI:** alucinação · não determinismo · interpretabilidade limitada · imprecisão.

---

## 3. Parâmetros de Inferência (cai SEMPRE)

| Parâmetro | Efeito |
|---|---|
| **Temperature** | Baixa (0) = determinístico · Alta (1) = criativo |
| **Top-p** | Amostra tokens cuja prob. acumulada atinge `p` |
| **Top-k** | Considera só os `k` tokens mais prováveis |
| **Max tokens** | Limita tamanho da saída |

---

## 4. Prompt Engineering

| Técnica | O que é |
|---|---|
| **Zero-shot** | Sem exemplos |
| **One-shot** | 1 exemplo |
| **Few-shot** | Alguns exemplos (formato/tom) |
| **Chain-of-thought** | Raciocínio passo a passo |
| **Template** | Prompt reutilizável com variáveis |
| **Negative prompt** | O que **não** fazer |

**Riscos:** exposição (vazamento) · poisoning (envenenamento de dados) · hijacking (sequestro do prompt) · jailbreak (contornar restrições).
**Boas práticas:** específico e conciso, experimentar, guardrails, **Bedrock Prompt Management** para versionar.

---

## 5. RAG × Fine-tuning × Prompt (a pergunta que mais cai)

| Abordagem | Muda os pesos? | Custo | Quando usar |
|---|---|---|---|
| **Prompt engineering** | Não | Baixo | Sempre primeiro |
| **RAG** | Não (injeta contexto na consulta) | Médio | Dados que **mudam**, conhecimento proprietário, **citar fonte**, reduzir alucinação |
| **Fine-tuning** | **Sim** (ajusta pesos) | Alto | Especializar tom/formato/domínio, dados rotulados |
| **Continuous pre-training** | Sim | Alto | Domínio profundo (jurídico/médico) |
| **Distillation** | — | Médio | Modelo menor mais barato/rápido |

> Dados que mudam com frequência → **RAG** (não retreine). Resposta grounded = RAG + validação de saída.

**Bedrock Knowledge Bases** = RAG gerenciado. **RLHF** = fine-tuning com feedback humano.

---

## 6. Serviço → Quando Usar

| Serviço | Quando usar |
|---|---|
| **Amazon Bedrock** | Acessar **FMs/LLMs via API** — Knowledge Bases, Agentes, Guardrails, Avaliação |
| **SageMaker AI** | **Treinar/implementar** seus próprios modelos (plataforma de ML) |
| **SageMaker JumpStart** | Modelos pré-treinados prontos p/ experimentar |
| **SageMaker Clarify** | Detectar **viés** + explicabilidade |
| **SageMaker Model Monitor** | Monitorar **drift** em produção |
| **SageMaker Model Cards** | Documentar o modelo |
| **Bedrock Guardrails** | Filtrar conteúdo **tóxico/PII** em entradas/saídas |
| **Bedrock Agents / AgentCore** | **Agentes** que usam ferramentas, multi-passos |
| **Bedrock Model Evaluation** | **Avaliar** qualidade dos FMs |
| **Amazon Transcribe** | Fala → texto |
| **Amazon Polly** | Texto → fala |
| **Amazon Translate** | Tradução |
| **Amazon Comprehend** | NLP: sentimentos, entidades, PII em texto |
| **Amazon Rekognition** | Imagens/vídeos/faces |
| **Amazon Lex** | Chatbot (voz/texto) |
| **Amazon Textract** | OCR de PDFs/formulários/notas |
| **Amazon Kendra** | Busca corporativa semântica |
| **Amazon Personalize** | Recomendações |
| **Amazon Forecast** | Séries temporais |
| **Amazon A2I** | Revisão humana de predições |
| **Amazon Q** | Assistente generativo da AWS |
| **QuickSight Q** | BI em linguagem natural |
| **Amazon Nova / Kiro / Strands Agents** | FMs da AWS / geração de conteúdo / agentes (2026) |

---

## 7. Avaliação de Modelos

| Métrica | Uso |
|---|---|
| **ROUGE** | Resumo (compara com referência) |
| **BLEU** | Tradução |
| **BERTScore** | Similaridade semântica |
| **LLM-as-a-judge** | LLM avalia outro LLM |
| **ML (tradicional)** | Accuracy, Precision, Recall, F1 |

**Negócio:** ROI, custo por interação, taxa de conclusão de tarefa, satisfação do usuário, CLV, conversão.

---

## 8. IA Responsável (D4)

| Item | Ferramenta AWS |
|---|---|
| Viés/fairness | **SageMaker Clarify** |
| Conteúdo tóxico/PII | **Bedrock Guardrails** |
| Revisão humana | **Amazon A2I** |
| Monitoramento de drift | **SageMaker Model Monitor** |
| Documentação do modelo | **SageMaker Model Cards** |
| Avaliação de viés/toxicidade | **Bedrock Model Evaluation** |

**Riscos legais:** infração de **propriedade intelectual**, saídas enviesadas, perda de confiança, risco ao usuário, alucinação.
**Características de dados:** inclusividade, diversidade, curadoria, balanceamento.

---

## 9. Segurança, Compliance e Governança (D5)

| Item | Ferramenta |
|---|---|
| Acesso (menor privilégio) | **IAM** |
| Criptografia em repouso/trânsito | **KMS** / TLS |
| Dados sensíveis no S3 | **Macie** |
| Acesso privado | **AWS PrivateLink** |
| Auditoria de API | **CloudTrail** |
| Compliance de configuração | **AWS Config** |
| Relatórios de conformidade | **Artifact** |
| Auditoria automatizada | **AWS Audit Manager** |
| Vulnerabilidades | **Inspector** |
| Prevenção de **prompt injection** | Guardrails + validação de entrada + output filtering |

**Grounding (reduzir alucinação):** RAG + output validation + confidence scoring.
**Governança de dados:** ciclo de vida, logging, residência, retenção, monitoramento.

---

## 10. Palavra-chave → Resposta (flash rápido)

| Cenário | Resposta |
|---|---|
| API de LLM pronto | **Bedrock** |
| Responder com documentos da empresa (sem retreinar) | **RAG / Knowledge Bases** |
| Conhecimento que muda muito | **RAG** |
| Especializar tom/formato | **Fine-tuning** |
| Filtrar conteúdo ofensivo | **Guardrails** |
| Agente com ferramentas | **Bedrock Agents** |
| Treinar modelo próprio | **SageMaker** |
| Fala→texto / texto→fala | **Transcribe / Polly** |
| OCR de PDF/nota | **Textract** |
| Sentimentos/entidades | **Comprehend** |
| Imagens/faces | **Rekognition** |
| Chatbot | **Lex** |
| Busca corporativa | **Kendra** |
| Recomendações | **Personalize** |
| Revisão humana de ML | **A2I** |
| Detectar viés | **Clarify** |
| Drift em produção | **Model Monitor** |
| Embeddings/vector DB | **OpenSearch / Aurora / Neptune / RDS-PG** |
| Avaliar FM | **Bedrock Model Evaluation** |
| Assistente generativo | **Amazon Q** |

---

## 11. Dicas que Caem na Prova

1. **Temperature:** 0 = determinístico (tarefas de precisão); alta = criativo (copy, brainstorm).
2. **RAG ≠ fine-tuning:** RAG não mexe nos pesos; é contexto na hora da consulta.
3. **LLMs não são determinísticos** — a mesma pergunta pode gerar respostas diferentes.
4. **Custo:** prompt > RAG > fine-tuning (do mais barato ao mais caro). Escolha o menor que resolve.
5. **Alucinação** é a limitação nº 1; mitigação = **RAG (grounding)**.
6. **SageMaker ≠ Bedrock:** SageMaker treina/gerencia; Bedrock serve FMs gerenciados.
7. **15 questões não valem nota** — responda todas, chute sem medo (sem penalidade).
8. **Corte é 700/1000** no total; pontuação compensatória (não precisa passar em cada domínio).
9. **Dados não treinam os FMs do Bedrock** por padrão — use Guardrails para proteger prompts.
10. Leia o requisito **não-funcional** do cenário (custo/latência/compliance/privacidade) — ele elimina distratores.

---

## 12. Erros Comuns (não caia nesses)

1. **RAG × fine-tuning** — RAG = contexto na consulta · fine-tuning = pesos
2. **Transcribe × Polly** — fala→texto × texto→fala
3. **Bedrock × SageMaker** — FMs gerenciados × plataforma de ML
4. **Clarify × Model Monitor** — viés/explainability × drift
5. **Guardrails × Clarify** — filtra conteúdo × mede viés
6. **Kendra × QuickSight Q** — busca corporativa × BI conversacional
7. **Zero-shot × few-shot** — sem exemplos × com exemplos
8. **Achar que saída é sempre igual** — não determinismo

---

## 13. Recursos Rápidos

| Recurso | Link |
|---|---|
| Página do exame | https://aws.amazon.com/certification/certified-ai-practitioner/ |
| Exam Guide (HTML) | https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/ai-practitioner-01.html |
| Skill Builder Exam Prep | https://skillbuilder.aws/category/exam-prep/ai-practitioner-AIF-C01 |
| Official Practice Questions | https://awscertificationpractice.benchprep.com/app/aws-certified-ai-practitioner-official-practice-question-set-aif-c01-v2 |
| Simulado deste repo | `index.html` (30 questões) |
| Slides de revisão | `estudo.html` |
| Material completo | `material-de-estudo.md` |

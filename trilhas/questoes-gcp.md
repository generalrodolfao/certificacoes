# Banco de Questões — Trilha GCP de Certificações em Dados e IA

> **14 questões de múltipla escolha (4 alternativas A–D)** para revisão da trilha
> Google Cloud de Dados e IA, atualizadas para o cenário de **2026** (pós Google Cloud
> Next '26).
>
> **Regra de ouro das provas Google:** as provas Professional são **case-based** — leia o
> cenário inteiro, elimine distratores e escolha a solução **mais serverless, managed e
> cost-effective**.

---

### Questão 1 — Cloud Digital Leader: fundamentos
**Pergunta:** Uma analista de negócios precisa consultar grandes volumes de dados estruturados da empresa usando SQL, sem se preocupar com infraestrutura, e obter respostas rápidas para decisões de negócio. Qual produto do Google Cloud atende a essa necessidade?
- A) Cloud Storage
- B) BigQuery
- C) Pub/Sub
- D) Cloud Spanner

**Resposta:** B — BigQuery é o data warehouse **serverless** do Google Cloud para consultas SQL analíticas em escala. Cloud Storage guarda objetos, Pub/Sub entrega mensagens de eventos e Spanner é um banco relacional transacional de baixa latência.

---

### Questão 2 — Cloud Digital Leader: transformação digital
**Pergunta:** Uma empresa quer migrar sua infraestrutura para a nuvem para reduzir custos fixos e parar de dimensionar servidores para o pico de demanda. Qual característica da nuvem melhor descreve esse benefício?
- A) Modelo de despesa de capital (capex) com hardware dedicado
- B) Modelo de despesa operacional (opex), pagando apenas pelo que usa, com escala elástica
- C) Capacidade limitada a contratos anuais de licenciamento
- D) Eliminação da necessidade de segurança e backup

**Resposta:** B — a nuvem transforma gasto de capital em gasto operacional e escala conforme a demanda (elasticidade), eliminando o dimensionamento para picos. Segurança e backup continuam sendo responsabilidade compartilhada.

---

### Questão 3 — Generative AI Leader: RAG vs fine-tuning
**Pergunta:** Uma seguradora quer que um assistente de IA responda perguntas com base na política de privacidade interna da empresa, citando a fonte, sem retreinar um modelo e minimizando alucinações. Qual técnica é a mais adequada?
- A) Fine-tuning do modelo com os documentos da empresa
- B) Prompt engineering com instruções genéricas
- C) RAG (grounding) conectando o modelo ao índice dos documentos
- D) Treinar um modelo do zero com dados proprietários

**Resposta:** C — o RAG injeta o contexto dos documentos da empresa no momento da consulta, dando grounding e fonte, o que reduz alucinação sem retreinar. Fine-tuning adapta tom/estilo, mas não insere fatos novos de forma confiável; treinar do zero é caro e desnecessário.

---

### Questão 4 — Generative AI Leader: avaliação de GenAI
**Pergunta:** Antes de lançar um assistente de IA generativa, o time quer medir objetivamente a qualidade das respostas (alucinação, aderência ao contexto e toxicidade). Qual abordagem no Google Cloud atende melhor?
- A) Selecionar outro modelo no Vertex AI Model Garden
- B) Usar as ferramentas de avaliação de modelos generativos do Vertex AI
- C) Monitorar a latência da API com o Cloud Monitoring
- D) Treinar um classificador customizado no BigQuery ML

**Resposta:** B — o Vertex AI oferece avaliação de GenAI (métricas de alucinação, aderência, grounding e responsabilidade). Model Garden serve para escolher modelos; Cloud Monitoring observa infraestrutura, não qualidade de conteúdo.

---

### Questão 5 — Associate Cloud Engineer: Cloud Run vs GKE
**Pergunta:** Uma startup precisa implantar uma API de classificação de texto como container, com escala automática até zero nos horários de baixo uso, sem custo de cluster ocioso e sem gerenciar nós. Qual opção é a mais serverless e cost-effective?
- A) Compute Engine com autoscaling de instâncias
- B) Google Kubernetes Engine (GKE)
- C) Cloud Run
- D) Dataproc

**Resposta:** C — o Cloud Run roda containers serverless, escala a zero e cobra apenas durante as requisições, sem gerenciar nós. Compute Engine e GKE exigem gerenciamento/custo de máquinas; Dataproc é para jobs Spark/Hadoop.

---

### Questão 6 — Associate Cloud Engineer: IAM
**Pergunta:** Uma service account de aplicação precisa **somente ler** os objetos de um bucket do Cloud Storage. Aplicando o princípio do menor privilégio, qual papel (role) IAM deve ser concedido?
- A) roles/storage.admin
- B) roles/storage.objectViewer
- C) roles/owner do projeto
- D) roles/storage.objectCreator

**Resposta:** B — objectViewer concede somente leitura dos objetos. admin e owner dão privilégios muito além do necessário; objectCreator permite criar objetos, mas não ler os existentes (e viola o menor privilégio para leitura).

---

### Questão 7 — Data Practitioner: análise e apresentação
**Pergunta:** Um analista de dados precisa criar dashboards interativos e compartilháveis para a diretoria a partir de dados já carregados no BigQuery, sem escrever código. Qual ferramenta do Google Cloud atende?
- A) Looker Studio
- B) Dataflow
- C) Dataproc
- D) Cloud Composer

**Resposta:** A — o Looker Studio cria dashboards visuais conectados diretamente ao BigQuery, sem código. Dataflow processa pipelines, Dataproc roda Spark e Composer orquestra workflows — nenhum é ferramenta de visualização para stakeholders.

---

### Questão 8 — Data Practitioner: orquestração
**Pergunta:** Um time precisa versionar, testar e agendar transformações SQL que alimentam tabelas analíticas do BigQuery de forma declarativa, sem gerenciar servidores. Qual ferramenta é a mais indicada?
- A) Cloud Functions executadas por cron
- B) Dataform
- C) Dataproc com PySpark
- D) Looker Studio

**Resposta:** B — o Dataform gerencia transformações SQL (SQLX) com versionamento, testes e agendamento nativo para BigQuery, tudo serverless e declarativo. Cloud Functions/dataproc adicionam código e infraestrutura desnecessários.

---

### Questão 9 — Professional Data Engineer: BigQuery (case-based)
**Pergunta:** (Cenário) Uma empresa acumula 10 TB de logs de eventos que crescem cerca de 100 GB/dia. As consultas analíticas filtram quase sempre por data e por cliente, e o time quer **reduzir custo e tempo de consulta** de forma cost-effective. Qual solução é a mais adequada?
- A) Particionar a tabela por dia e clusterizar por cliente
- B) Desnormalizar todos os dados em uma única tabela sem particionamento
- C) Mover os logs para Cloud Storage e consultar via Hive partitioning a cada execução
- D) Criar apenas views materializadas sobre a tabela original

**Resposta:** A — particionamento por data e clustering por cliente limitam o escaneamento (bytes cobrados) e aceleram as consultas. Sem particionamento a tabela varre tudo; o caminho via Cloud Storage complica sem ganho; views materializadas complementam, mas não substituem o desenho físico da tabela.

---

### Questão 10 — Professional Data Engineer: Dataflow + Pub/Sub (case-based)
**Pergunta:** (Cenário) Uma fábrica envia milhões de leituras de sensores por minuto. O time precisa processar a telemetria **em tempo real**, agregar por janelas de 5 minutos e entregar os resultados com processamento confiável de eventos, tolerando picos. Qual arquitetura é a mais Google-like?
- A) Batch diário com Dataproc sobre arquivos do Cloud Storage
- B) Pub/Sub como ingestão + Dataflow (Apache Beam) com janelamento em streaming
- C) Consultas contínuas de um cluster de Bigtable lendo diretamente os sensores
- D) Cloud Functions individual por mensagem fazendo agregações em memória

**Resposta:** B — Pub/Sub absorve picos de ingestão e o Dataflow executa pipelines Beam em streaming com janelamento e entrega at-least-once. Batch não atende tempo real; Bigtable é armazenamento, não processamento; Cloud Functions sem estado não sustenta agregações por janela.

---

### Questão 11 — Professional ML Engineer: MLOps (case-based)
**Pergunta:** (Cenário) Um time treina modelos de ML em notebooks e reimplanta manualmente em produção a cada nova versão, gerando modelos irreproduzíveis e sem rastreabilidade. O time quer **CI/CD de ML com pipelines reproduzíveis, versionamento e deploy governado**. Qual é a prática recomendada?
- A) Manter notebooks versionados no GitHub e reexecutar manualmente
- B) Automatizar o ciclo com Vertex AI Pipelines (Kubeflow) + Vertex AI Model Registry + endpoints gerenciados
- C) Agendar o treinamento com cron jobs no Compute Engine
- D) Usar o AutoML apenas, sem registro de modelos

**Resposta:** B — Vertex AI Pipelines orquestra o ciclo de ML reproduzível (dados → treino → validação → deploy), o Model Registry versiona os artefatos e os endpoints gerenciados fazem o deploy. Notebooks + cron e deploy manual violam os requisitos de CI/CD e rastreabilidade que a prova cobra.

---

### Questão 12 — Professional ML Engineer: monitoramento (case-based)
**Pergunta:** (Cenário) Um modelo de previsão de churn em produção começa a apresentar queda de performance dois meses após o deploy, embora o pipeline de retreinamento esteja rodando normalmente. A investigação aponta mudança no perfil dos dados de entrada dos clientes. Qual prática o time deve adotar?
- A) Retreinar o modelo apenas quando a acurácia de teste cair abaixo de um limiar
- B) Ativar o Vertex AI Model Monitoring para detectar drift de features e skew
- C) Aumentar o número de epochs do treinamento
- D) Trocar para um modelo com mais parâmetros

**Resposta:** B — o Vertex AI Model Monitoring detecta **drift** (mudança na distribuição das features ao longo do tempo) e **skew** (diferença entre treino e produção), que são as causas típicas de degradação. Ajustar treinamento ou trocar de modelo trata o sintoma, não a causa raiz.

---

### Questão 13 — Vertex AI / Gemini: agentes (pós Next '26)
**Pergunta:** Após o Google Cloud Next '26, uma empresa quer construir agentes de IA generativa que conversam com os clientes e executam ações usando sistemas internos (ERP, CRM) e chamadas de ferramentas/APIs. Qual plataforma Google é a mais indicada?
- A) Vertex AI Pipelines
- B) Gemini Enterprise Agent Platform (plataforma de agentes do Google Cloud)
- C) Vertex AI Model Garden
- D) BigQuery ML

**Resposta:** B — o **Gemini Enterprise Agent Platform** (destaque do Next '26 e incluído na reformulação do PMLE) é a plataforma para desenvolver, orquestrar e governar agentes com ferramentas e APIs. Pipelines orquestra treinamento de ML, Model Garden seleciona modelos e BigQuery ML faz ML em SQL.

---

### Questão 14 — PMLE / GenAI: pré-treinado vs fine-tuning (case-based)
**Pergunta:** (Cenário) Um escritório de advocacia quer usar o Gemini para resumir contratos no tom formal do seu domínio. O time já validou que o modelo responde bem aos fatos dos documentos e precisa agora ajustar o **estilo de saída** com poucos exemplos de respostas-modelo, sem retreinar. Qual técnica é a mais cost-effective?
- A) Prompt engineering com exemplos (few-shot) e instruções de tom
- B) Fine-tuning completo do Gemini com o corpus de contratos
- C) RAG apenas, sem alterar as instruções de estilo
- D) Treinar um LLM do zero com dados proprietários

**Resposta:** A — few-shot prompt engineering adapta tom/estilo rapidamente, sem custo de treinamento. Fine-tuning só se justifica para dominar tarefa/domínio com dados suficientes; RAG fornece fatos, mas não controla o estilo de saída; treinar do zero é proibitivo e desnecessário.

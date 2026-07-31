# Banco de Questões — Trilha AWS de Certificações (Dados & IA)

> **Atualizado em 2026.** Questões de múltipla escolha (4 alternativas) cobrindo CLF-C02, AIF-C01, MLA-C01/C02, DEA-C01 e AIP-C01, com nível de dificuldade misto (fácil/médio/difícil) e cenários de escolha de serviço. Fatos alinhados ao catálogo AWS vigente em julho/2026.

---

## Questão 1 — Níveis de certificação AWS (fácil)

**Pergunta:** Em quantos níveis a AWS organiza seu ecossistema de certificações e qual é o objetivo do nível Foundational?

- A) Três níveis; o Foundational valida domínio avançado de arquitetura em produção
- B) Dois níveis; o Foundational exige pré-requisito de um Associate
- C) Quatro níveis; o Foundational oferece alfabetização em nuvem/IA, sem pré-requisito
- D) Quatro níveis; o Foundational exige 2+ anos de experiência em cloud

**Resposta:** C — A AWS tem quatro níveis (Foundational, Associate, Professional e Specialty). O Foundational é o ponto de entrada para alfabetização em nuvem/IA, sem pré-requisito de experiência (ex.: CLF-C02 e AIF-C01).

---

## Questão 2 — CLF-C02: modelo de responsabilidade compartilhada (médio)

**Pergunta:** Uma empresa usa apenas serviços de infraestrutura (IaaS), como EC2 e VPC, na AWS. No modelo de responsabilidade compartilhada, de quem é a responsabilidade pelo sistema operacional da instância EC2?

- A) Somente da AWS
- B) Somente do cliente
- C) Compartilhada: AWS cuida da camada física, o cliente cuida do SO e de tudo acima dele
- D) Da AWS, porque é um serviço gerenciado

**Resposta:** B — Em serviços IaaS (EC2/VPC), o cliente é responsável por tudo acima do hipervisor: sistema operacional, aplicações e dados. A AWS é responsável pela infraestrutura física, rede e hipervisor. Essa é uma distinção clássica da CLF-C02.

---

## Questão 3 — IAM: least privilege (fácil)

**Pergunta:** Qual é a prática de segurança recomendada pela AWS ao conceder permissões a roles, usuários e serviços (ex.: uma função Lambda que lê de um bucket S3)?

- A) Conceder acesso de administrador para simplificar a operação
- B) Aplicar o princípio do menor privilégio (least privilege), concedendo apenas as permissões mínimas necessárias
- C) Usar a conta root em todos os ambientes
- D) Conceder acesso total ao serviço somente quando o pipeline falhar

**Resposta:** B — O princípio do menor privilégio é transversal a todas as provas AWS: cada role deve ter apenas as permissões necessárias para sua função. Questões da prova costumam eliminar alternativas mais permissivas em favor da opção "least privilege".

---

## Questão 4 — S3: armazenamento e data lake (médio)

**Pergunta:** Você está desenhando um data lake na AWS para alimentar modelos de ML. O time precisa armazenar dados brutos em qualquer formato (parquet, JSON, imagens) com versionamento, políticas de lifecycle e custo baixo. Qual serviço é o mais adequado?

- A) Amazon Redshift
- B) Amazon DynamoDB
- C) Amazon S3
- D) Amazon RDS

**Resposta:** C — O S3 é o serviço de armazenamento de objetos usado como data lake e fonte de dados para treino (SageMaker), com versionamento, lifecycle policies e baixo custo. Redshift (A) é data warehouse, DynamoDB (B) é NoSQL de aplicação e RDS (D) é relacional.

---

## Questão 5 — Bedrock: RAG e Knowledge Bases (médio)

**Pergunta:** Uma empresa quer criar um chatbot que responda com base em documentos internos (políticas e manuais), sem retreinar um foundation model, e precisa que as respostas citem fontes. Qual abordagem com Amazon Bedrock é a mais recomendada?

- A) Fazer fine-tuning de um foundation model com os documentos
- B) Usar Amazon Bedrock Knowledge Bases com RAG (embeddings + consulta vetorial)
- C) Criar um bucket S3 público e usar o modelo sem contexto
- D) Usar um modelo de classificação discriminativo treinado sob demanda

**Resposta:** B — RAG com Bedrock Knowledge Bases recupera trechos relevantes dos documentos e os injeta no prompt, sem retreinar o modelo, com custo menor e respostas rastreáveis a fontes. Fine-tuning (A) não é necessário para busca em documentos e tem custo/operação maiores.

---

## Questão 6 — SageMaker: ciclo de vida de ML (médio)

**Pergunta:** Um ML Engineer precisa orquestrar o ciclo completo de ML na AWS — pré-processamento, treino, tuning de hiperparâmetros, registro de modelo e deploy em endpoint com monitoramento. Qual combinação de recursos do SageMaker atende melhor?

- A) SageMaker Processing → Training → Tuning → Model Registry → Endpoint + Model Monitor
- B) Somente SageMaker Notebooks com treino manual
- C) SageMaker Studio exclusivamente para versionar código
- D) SageMaker Ground Truth para treinar todos os modelos

**Resposta:** A — O fluxo canônico da MLA-C01 é Processamento → Treino → Tunagem → Registro no Model Registry → Deploy em endpoint com monitoramento de drift (Model Monitor). Notebooks sozinhos (B) não dão orquestração e reprodutibilidade em produção.

---

## Questão 7 — AIF-C01: IA generativa vs discriminativa (fácil)

**Pergunta:** Qual das alternativas descreve corretamente a diferença entre IA generativa e IA discriminativa?

- A) A generativa classifica dados existentes; a discriminativa cria conteúdo novo
- B) A generativa gera novos dados (texto, imagem, áudio) aprendendo a distribuição dos dados; a discriminativa separa/classifica categorias
- C) A discriminativa é sempre não supervisionada; a generativa é sempre supervisionada
- D) Não há diferença; os termos são intercambiáveis

**Resposta:** B — Modelos generativos aprendem a distribuição dos dados e geram conteúdo novo (texto, imagem, áudio); modelos discriminativos aprendem fronteiras entre classes para classificação/regressão. Essa distinção é cobrada na AIF-C01.

---

## Questão 8 — AIF-C01: prompt engineering (médio)

**Pergunta:** Em um prompt de few-shot, o que o usuário fornece ao foundation model e qual é o objetivo?

- A) Apenas a instrução, sem exemplos; o modelo descobre o padrão sozinho
- B) Alguns exemplos de entrada-saída desejada, para o modelo imitar o padrão sem retreinar
- C) Código-fonte do modelo para ajuste manual
- D) Dados rotulados suficientes para um treinamento completo

**Resposta:** B — Few-shot fornece um pequeno conjunto de exemplos (input → output esperado) no próprio prompt, guiando o modelo a seguir o padrão sem atualização de pesos. Zero-shot (A) não usa exemplos.

---

## Questão 9 — Cenário: escolha entre SageMaker e Bedrock (difícil)

**Pergunta:** Uma startup quer um assistente de código para desenvolvedores. A equipe já tem um LLM proprietário pré-treinado rodando em GPU própria e precisa de máxima flexibilidade de arquitetura, além de já dominar infraestrutura de ML. Qual abordagem na AWS faz mais sentido?

- A) Usar Amazon Bedrock com foundation models de terceiros
- B) Hospedar o modelo próprio no SageMaker com endpoint gerenciado e autoscaling
- C) Usar Amazon QuickSight para analisar o código
- D) Usar Amazon DynamoDB para armazenar o modelo

**Resposta:** B — Quando já existe um modelo próprio e a equipe quer controle total da arquitetura/infra, o SageMaker é a escolha (endpoint gerenciado, autoscaling, Model Monitor). Bedrock (A) é ideal para consumir FMs gerenciados sem gerenciar infra. QuickSight (C) é BI e DynamoDB (D) é banco, não serve para servir modelos.

---

## Questão 10 — DEA-C01: streaming vs batch (médio)

**Pergunta:** Uma empresa de e-commerce precisa ingerir eventos de cliques do site em tempo quase real para atualizar recomendações e alimentar análises imediatas. Qual combinação de serviços atende melhor o requisito de streaming?

- A) Amazon Kinesis Data Streams para captura em tempo real + consumidores processando os eventos
- B) AWS Glue executado uma vez por dia em lote
- C) Amazon S3 com transferência manual de arquivos CSV
- D) Amazon RDS replicando dados em batch noturno

**Resposta:** A — Kinesis Data Streams é o serviço de ingestão de streaming da AWS, permitindo captura e processamento contínuo de eventos. Glue (B) é batch e não atende latência quase real; as alternativas C e D também são batch/manual.

---

## Questão 11 — DEA-C01: arquitetura de data lake (difícil)

**Pergunta:** Uma empresa precisa conceder acesso fino a tabelas de um data lake no S3, com catalogação centralizada e políticas de governança por departamento. Quais serviços compõem a arquitetura recomendada?

- A) S3 + Amazon Lake Formation + AWS Glue Data Catalog
- B) S3 + EC2 + VPC
- C) DynamoDB + CloudFront
- D) S3 + IAM apenas, sem catálogo

**Resposta:** A — A arquitetura de data lake recomendada na DEA-C01 combina S3 (armazenamento), Glue Data Catalog (catálogo de tabelas) e Lake Formation (governança/permissões em nível de tabela e coluna). IAM sozinho (D) não entrega controle fino em nível de tabela nem catálogo.

---

## Questão 12 — MLA: transição MLA-C01 → MLA-C02 (difícil)

**Pergunta:** Em 2026, a AWS está em processo de transição da certificação Machine Learning Engineer. Qual afirmação está correta?

- A) A MLS-C01 continua ativa e é a única certificação de ML
- B) O MLA-C02 abre inscrições em 01/09/2026; o MLA-C01 sai de linha em inglês em 28/09/2026, e a MLS-C01 foi aposentada em 31/03/2026
- C) A MLS-C01 foi substituída pela DEA-C01
- D) O MLA-C01 nunca existiu; a AWS lançou direto a AIP-C01

**Resposta:** B — O MLA-C02 abre em 01/09/2026, o MLA-C01 é descontinuado em 28/09/2026 e a MLS-C01 foi aposentada em 31/03/2026, substituída pela MLA-C01. Quem possui MLS-C01 mantém a credencial por 3 anos. Planeje fazer a C02 ou concluir a C01 antes do prazo.

---

## Questão 13 — AIP-C01: agentes e guardrails (difícil)

**Pergunta:** Ao produzir uma aplicação de IA generativa com agentes no Bedrock para atendimento ao cliente, um time precisa evitar que o agente execute ações fora de escopo e impedir prompt injection. Qual mecanismo nativo do Bedrock deve ser aplicado?

- A) Amazon GuardDuty na função Lambda
- B) Amazon Bedrock Guardrails com políticas para inputs e outputs (filtros de conteúdo e actions do agente)
- C) AWS WAF na API Gateway
- D) CloudTrail para bloquear chamadas do agente

**Resposta:** B — Os Guardrails do Bedrock aplicam políticas em tempo real sobre inputs e outputs (tópicos bloqueados, filtros de conteúdo, PII e regras de ação), reduzindo prompt injection e ações fora de escopo. GuardDuty (A), WAF (C) e CloudTrail (D) não fazem esse controle semântico de LLM.

---

## Questão 14 — Cenário: renovação e benefícios (fácil)

**Pergunta:** Um profissional possui a AIF-C01 e está prestes a fazer a MLA-C01. Segundo as políticas AWS, o que acontece com a renovação e quais benefícios ele ganha ao passar?

- A) Nada muda; a AIF-C01 continua válida por conta própria
- B) Passar na MLA-C01 renova automaticamente a AIF-C01, e o profissional pode usar o cupom de 50% de desconto no próximo exame
- C) Passar na MLA-C01 não renova a AIF-C01; seria necessário refazer a prova
- D) A AIF-C01 passa a valer 5 anos após a MLA-C01

**Resposta:** B — Todas as certificações AWS valem 3 anos e passar em um exame de nível superior recertifica automaticamente as de níveis anteriores (MLA renova AIF). Certificados ganham cupom de 50% no próximo exame — custo total da trilha cai de ~US$ 650 para ~US$ 400.

---

*Fonte: aws.amazon.com/certification (exam guides oficiais CLF-C02, AIF-C01, MLA-C01/C02, DEA-C01, AIP-C01). Verifique sempre o exam guide oficial antes de agendar.*

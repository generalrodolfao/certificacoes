# Banco de Questões — Trilha Azure (Dados & IA)

> **Atualizado em julho/2026** — questões alinhadas ao catálogo vigente (AZ-900, AI-901, AB-620, AI-103, AI-300, DP-900, DP-700, DP-600, DP-300, Microsoft Foundry, Fabric, Azure OpenAI, RAG, agentes, responsible AI).

---

## Questões de Fundamentos (AZ-900, AI-901, DP-900)

### Questão 1 — Modelos de custo (AZ-900)
**Pergunta:** Uma startup deseja pagar apenas pelo que consumir, sem investimento inicial em hardware e com possibilidade de aumentar e reduzir a capacidade conforme a demanda. Qual modelo de preço do Azure atende melhor esse cenário?

- A) Reserved Capacity com contrato de 3 anos
- B) Pay-as-you-go com escalonamento automático
- C) Hybrid Benefit aplicado ao licenciamento
- D) Capex com compra antecipada de infraestrutura

**Resposta:** B — O pay-as-you-go cobra apenas o consumo real (modelo opex), ideal para cargas variáveis sem investimento inicial. Reserved Capacity (A) exige compromisso antecipado e é melhor para carga previsível; Capex (D) é o modelo tradicional de datacenter próprio.

### Questão 2 — Governança e segurança (AZ-900)
**Pergunta:** Uma empresa precisa garantir que ninguém exclua recursos em produção sem autorização, e que as regras sejam reaplicadas mesmo quando novos recursos são criados. Quais serviços combinam melhor para esse controle?

- A) Azure Policy + Azure Blueprints apenas
- B) Azure RBAC + Azure Policy
- C) Network Security Groups + Azure Firewall
- D) Azure Monitor + Application Insights

**Resposta:** B — O RBAC controla *quem* tem permissão para agir (roles atribuídas a identidades), enquanto o Azure Policy impõe *regras de conformidade* automaticamente a novos recursos. NSG/Firewall (C) protegem rede, e Monitor (D) observa, não impede exclusão.

### Questão 3 — Foundry vs. Azure Machine Learning (AI-901)
**Pergunta:** Um desenvolvedor quer construir, em um único hub, um aplicativo com modelos de IA generativa, orquestração de agentes, avaliação de respostas e deployment de modelos de catálogo. Qual serviço é o destino recomendado em 2026?

- A) Azure Machine Learning (workspace clássico)
- B) Microsoft Foundry
- C) Power BI
- D) Azure SQL Database

**Resposta:** B — O Microsoft Foundry (evolução do Azure AI Studio) é o hub unificado para apps generativos, agentes, playground e avaliação. O Azure Machine Learning (A) segue voltado a MLOps/treinamento clássico, e não é o foco do cenário de app generativo.

### Questão 4 — Fundamentos de dados (DP-900)
**Pergunta:** Uma aplicação de streaming de dados exige alta velocidade de escrita, baixa latência de leitura e schema flexível, com dados não relacionais. Qual opção de armazenamento do Azure atende melhor?

- A) Azure SQL Database com índices otimizados
- B) Azure Cosmos DB
- C) Azure Blob Storage em camada Archive
- D) Azure Data Lake Storage apenas para dados analíticos

**Resposta:** B — O Cosmos DB oferece bancos NoSQL distribuídos globalmente com escrita de baixa latência e schema flexível, ideal para streaming/alta velocidade. SQL (A) é relacional e rígido em schema; Archive (C) é frio e lento para leitura.

### Questão 5 — Responsible AI (AI-901)
**Pergunta:** Um chatbot corporativo passou a dar respostas diferentes e injustas para o mesmo pedido dependendo do perfil do usuário. Qual princípio de Responsible AI foi violado e qual recurso ajuda a detectar o problema?

- A) Accountability — mitigado com Azure Policy
- B) Fairness — mitigado com avaliação de dados e filtros de conteúdo
- C) Transparency — mitigado com relatórios de custo
- D) Privacy — mitigado com criptografia em repouso

**Resposta:** B — Viés e tratamento desigual configuram violação de **fairness** (justiça). A correção passa por avaliar conjuntos de dados, medir métricas de justiça e calibrar filtros de conteúdo nos pipelines de IA. Accountability (A) trata de responsabilização e não detecta viés de resposta.

### Questão 6 — Serviços de IA aplicados (AI-901)
**Pergunta:** Uma empresa precisa extrair automaticamente campos como nome, valor e data de notas fiscais digitalizadas em PDF. Qual serviço de IA do Azure é o mais adequado?

- A) Azure AI Document Intelligence
- B) Azure AI Translator
- C) Azure AI Vision (face/OCR genérico)
- D) Azure AI Language (análise de sentimento)

**Resposta:** A — O Document Intelligence extrai **campos estruturados** de documentos (análise de formulários), exatamente o cenário de notas fiscais. O OCR do Vision (C) só extrai texto, sem estruturar campos nomeados como valor e data.

### Questão 7 — IA generativa e tokens (AI-901)
**Pergunta:** Sobre modelos generativos no Microsoft Foundry, qual afirmação está correta?

- A) A temperatura define o número máximo de tokens de saída
- B) O parâmetro top-p controla a aleatoriedade acumulando probabilidades até o limite
- C) System prompt não influencia o comportamento do modelo
- D) Tokens são unidades de custo iguais para qualquer modelo de qualquer fabricante

**Resposta:** B — O top-p (nucleus sampling) seleciona tokens cuja probabilidade acumulada atinge o limite definido; a temperatura (A) é que controla a aleatoriedade. O system prompt (C) define o comportamento e o estilo. A contagem de tokens (D) varia por tokenizador e modelo.

---

## Questões de IA generativa, RAG e agentes (AB-620, AI-103)

### Questão 8 — RAG: quando usar (AI-103)
**Pergunta:** Um cliente quer que o assistente responda perguntas sobre políticas internas confidenciais da empresa, que mudam com frequência, sem que os modelos sejam retreinados. Qual abordagem é a mais indicada?

- A) Fine-tuning do modelo com documentos históricos
- B) Retrieval-Augmented Generation (RAG) com índice dos documentos atualizados
- C) Prompt caching de respostas estáticas
- D) Usar apenas o conhecimento de treino do modelo base

**Resposta:** B — O RAG consulta uma base indexada atualizada a cada pergunta, resolvendo conteúdo dinâmico e confidencial sem retreinar. O fine-tuning (A) é caro e não captura mudanças frequentes. O conhecimento do modelo base (D) não cobre políticas internas privadas.

### Questão 9 — Embeddings e indexação (AI-103)
**Pergunta:** No fluxo RAG, qual é a finalidade de transformar os documentos em embeddings?

- A) Comprimir os arquivos para economizar armazenamento no OneLake
- B) Representar textos como vetores numéricos para busca por similaridade semântica
- C) Criptografar os documentos antes de enviar ao modelo
- D) Converter os documentos para formato Markdown para exibição

**Resposta:** B — Embeddings convertem textos em vetores de alta dimensão, permitindo busca por **similaridade semântica** (o Azure AI Search retorna os trechos mais relevantes para o contexto). Não têm função de compressão (A), criptografia (C) ou formatação (D).

### Questão 10 — Deploy e custo de modelos (AI-103)
**Pergunta:** Um time precisa de latência previsível e capacidade garantida para um assistente crítico de produção, mas os custos fixos incomodam no início. Qual estratégia de deployment no Foundry equilibra o cenário?

- A) Usar sempre pay-as-you-go em provisioned throughput
- B) Começar com pay-as-you-go (serverless) e migrar para provisioned throughput quando a demanda estabilizar
- C) Implantar sempre provisioned throughput máximo desde o dia 1
- D) Não fazer deploy, usar apenas o playground da UI

**Resposta:** B — O pay-as-you-go (serverless) cobra por uso e é ideal para validar; o **provisioned throughput** garante capacidade e latência previsível para produção estável. Bloquear-se em provisioned máximo desde o início (C) gera custo ocioso. O playground (D) não serve para produção.

### Questão 11 — Orquestração de agentes (AB-620 / AI-103)
**Pergunta:** Um agente no Microsoft Foundry precisa buscar dados de um sistema externo usando ferramentas. Qual das opções é um mecanismo correto para integrar essa ferramenta ao agente?

- A) Ferramentas MCP (Model Context Protocol) ou APIs registradas como tools do agente
- B) Reescrever o banco de dados do sistema externo em um modelo de linguagem
- C) Usar o agente apenas para gerar texto, sem chamadas externas
- D) Embutir credenciais do sistema externo no código do agente

**Resposta:** A — Agentes executam ferramentas via **MCP** ou APIs/tools registradas (função, REST), permitindo chamadas externas controladas. Reescrever dados em um LLM (B) é inválido e inseguro; embutir credenciais (D) viola as melhores práticas (use Key Vault/managed identity).

### Questão 12 — Agentes no Copilot Studio (AB-620)
**Pergunta:** Em um agente construído no Microsoft Copilot Studio, um tópico precisa acessar dados de um Dataverse. Qual prática está alinhada ao exame AB-620?

- A) Criar uma ferramenta/conector que chama os dados do Dataverse e usá-la no tópico do agente
- B) Digitar os dados manualmente dentro do tópico sempre que mudarem
- C) Desabilitar a autorização para simplificar o acesso
- D) Usar apenas respostas de IA generativa sem referência a fontes

**Resposta:** A — O AB-620 cobra a integração de **ferramentas e conectores** (Dataverse, Power Automate, API, MCP) dentro dos tópicos do agente, com governança de acesso. Dados digitados manualmente (B) não escalam; desabilitar autorização (C) viola segurança. Respostas sem fonte (D) contradizem o modelo "generative answers" baseado em fontes.

### Questão 13 — RAG vs. fine-tuning (AI-103) [cenário]
**Pergunta:** Uma empresa quer que um modelo aprenda o **tom de voz e estilo** específico da marca para gerar e-mails de marketing, mantendo os fatos sobre produtos atualizados por catálogo. Qual combinação é mais eficiente?

- A) Apenas RAG com todos os e-mails antigos
- B) Apenas fine-tuning do modelo
- C) Fine-tuning para o estilo/tom + RAG para os dados de catálogo atualizados
- D) Prompt caching para todo o conteúdo

**Resposta:** C — O fine-tuning fixa o **estilo/tom** da marca no modelo, enquanto o RAG injeta **fatos atualizados** (catálogo) por consulta. Essa combinação é o padrão do AI-103. RAG sozinho (A) não ensina estilo; fine-tuning sozinho (B) fica desatualizado nos fatos.

### Questão 14 — Avaliação e monitoramento de apps de IA (AI-103) [cenário]
**Pergunta:** Antes de publicar um assistente, o time precisa medir se as respostas estão alinhadas ao contexto e sem alucinações, comparando com um conjunto de dados de referência. Qual recurso do Microsoft Foundry cumpre essa função?

- A) Azure Monitor + alertas de custo
- B) Avaliação (evaluation) do app com datasets de testes e métricas como groundedness
- C) Log Analytics apenas para auditoria de acesso
- D) Azure Policy para bloquear deploys

**Resposta:** B — As **avaliações** do Foundry rodam o app contra datasets de teste e geram métricas como **groundedness** (adesão ao contexto), helpfulness e safety. Monitor (A) observa infra/custo, mas não mede qualidade de resposta. Policy (D) trata de conformidade, não de qualidade generativa.

---

## Gabarito rápido

| Questão | Tema | Resposta |
|---|---|---|
| 1 | Modelos de custo (AZ-900) | B |
| 2 | RBAC + Policy (AZ-900) | B |
| 3 | Microsoft Foundry (AI-901) | B |
| 4 | Cosmos DB / NoSQL (DP-900) | B |
| 5 | Responsible AI / fairness (AI-901) | B |
| 6 | Document Intelligence (AI-901) | A |
| 7 | Tokens, top-p, system prompt (AI-901) | B |
| 8 | RAG (AI-103) | B |
| 9 | Embeddings (AI-103) | B |
| 10 | Deploy/custo (AI-103) | B |
| 11 | Orquestração de agentes (AB-620/AI-103) | A |
| 12 | Copilot Studio + Dataverse (AB-620) | A |
| 13 | Fine-tuning + RAG (AI-103) | C |
| 14 | Avaliação de apps (AI-103) | B |

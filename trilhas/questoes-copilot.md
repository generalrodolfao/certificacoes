# Banco de Questões — Trilha Copilot (Microsoft 365 / Copilot Studio / Agentes)

> **Atualizado em julho/2026** — questões alinhadas ao catálogo vigente (AB-900, AB-620, AI-103, AB-410, AB-100, Microsoft 365 Copilot, Copilot Studio, agentes, Microsoft Graph, Purview, identidade/Entra ID e o esclarecimento sobre MS-4001/MS-4002 serem cursos, não exames).

---

## Questões de Fundamentos e Administração (AB-900)

### Questão 1 — Certificação fundamentals de Copilot (AB-900)
**Pergunta:** Uma profissional de TI quer a certificação *fundamentals* da Microsoft que valida a administração de Copilot e de agentes no Microsoft 365, no catálogo vigente de 2026. Qual exame ela deve fazer?

- A) MS-900 — Microsoft 365 Fundamentals
- B) AB-900 — Microsoft 365 Copilot and Agent Administration Fundamentals
- C) MS-4001 — Build collaborative apps for Microsoft Teams
- D) MS-4002 — Prepare security and compliance to support Microsoft 365 Copilot

**Resposta:** B — A **AB-900** é a fundamentals de Copilot (GA fev/2026), substituindo a **MS-900**, aposentada em 31/03/2026. MS-4001 e MS-4002 (C e D) são **cursos**, não exames de certificação — não existe "certificação MS-4001/MS-4002".

### Questão 2 — Governança de agentes (AB-900)
**Pergunta:** Uma organização vai liberar agentes criados por usuários no Copilot Studio. Onde o administrador controla a aprovação, o monitoramento e a governança desses agentes em produção?

- A) Diretamente no editor do Copilot Studio, sem intervenção administrativa
- B) Nos admin centers do Microsoft 365 e do Power Platform, com políticas e aprovação de publicação
- C) Apenas no portal do Microsoft Entra, via grupos de segurança
- D) Não é possível governar agentes — eles são publicados automaticamente

**Resposta:** B — O AB-900 cobra a **governança de agentes**: criação, edição, teste, publicação e monitoramento são administrados via **Microsoft 365 Admin Center e Power Platform Admin Center**, com aprovação e políticas. Editor sozinho (A) não governa; Entra (C) cuida de identidade, não do ciclo de vida do agente; "sem governança" (D) é falso.

### Questão 3 — Copilot no Word e grounding (AB-900 / uso)
**Pergunta:** Um usuário pede ao Copilot no Word para resumir o conteúdo de vários documentos que estão em uma biblioteca do SharePoint da empresa. Qual afirmação melhor descreve como o Copilot decide o que pode usar?

- A) Ele acessa livremente todos os arquivos do tenant para maximizar a produtividade
- B) Ele consulta o Microsoft Graph, mas só usa conteúdo que o usuário tem permissão de acessar
- C) Ele usa apenas o conhecimento de treino do modelo de linguagem
- D) Ele requer aprovação manual do administrador para cada documento

**Resposta:** B — O Copilot **grounda** as respostas no conteúdo do tenant via **Microsoft Graph**, respeitando as permissões existentes (SharePoint, OneDrive, Exchange). Não há "acesso livre" (A), nem dependência só do treino (C) — e o controle é feito por permissão, não por aprovação manual a cada documento (D).

### Questão 4 — Copilot no Excel (uso)
**Pergunta:** Um analista precisa transformar uma coluna com datas em texto livre em um formato de data consistente e gerar uma coluna de insights calculados. Qual é a forma mais alinhada de usar o Copilot no Excel?

- A) Pedir ao Copilot para reescrever manualmente cada célula
- B) Usar prompts para transformar colunas e criar fórmulas/colunas calculadas com base nos dados
- C) Exportar os dados para o Word e pedir um resumo
- D) Copiar os dados para o PowerPoint para análise

**Resposta:** B — O Copilot no Excel entende o modelo de dados da planilha e executa **transformações de colunas**, fórmulas e colunas calculadas por prompt. Editar célula a célula (A) não usa o recurso; Word/PowerPoint (C/D) não fazem análise estruturada de planilha.

### Questão 5 — Copilot no Outlook (uso)
**Pergunta:** Um gestor precisa consolidar o status de vários projetos a partir de um longo thread de e-mails e responder ao cliente. Qual uso do Copilot no Outlook é o mais indicado?

- A) Usar "Summarize thread" para extrair pontos-chave e "Draft with Copilot" para redigir a resposta
- B) Reler todos os e-mails manualmente e responder no Bloco de Notas
- C) Apagar o thread e recomeçar
- D) Encaminhar o thread para o Teams sem resumo

**Resposta:** A — "**Summarize thread**" condensa conversas longas e "**Draft with Copilot**" redige a resposta com o contexto extraído, com tom e idioma ajustáveis por prompt. As demais opções ignoram os recursos nativos do Outlook.

---

## Questões de Dados, Segurança e Identidade (M365 Copilot vs. ChatGPT enterprise / MS-4002)

### Questão 6 — M365 Copilot vs. ChatGPT enterprise (dados da organização)
**Pergunta:** Por que o Microsoft 365 Copilot consegue responder sobre dados internos da empresa (documentos, e-mails, reuniões) enquanto uma ferramenta de IA genérica de uso pessoal não consegue?

- A) Porque o Copilot usa uma rede neural maior e mais cara
- B) Porque ele tem acesso autenticado ao Microsoft Graph do tenant, com permissões do usuário, além do modelo de linguagem
- C) Porque ele baixa os arquivos da empresa para o servidor do modelo
- D) Porque o GPT empresarial é bloqueado por firewall

**Resposta:** B — O Copilot combina o modelo com a **camada de orquestração** que consulta o **Microsoft Graph** (e-mails, arquivos, calendário) **autenticado como o usuário**, respeitando as permissões. Uma ferramenta de uso pessoal não tem acesso autenticado aos dados da organização. Não é "modelo maior" (A), nem download permanente para treino (C).

### Questão 7 — Limite de acesso por permissões (segurança)
**Pergunta:** Um usuário sem acesso a uma pasta confidencial do SharePoint pede ao Copilot informações sobre os arquivos dessa pasta. O que deve acontecer?

- A) O Copilot exibe o conteúdo mesmo assim, pois "a IA sabe tudo"
- B) O Copilot respeita as permissões existentes e não devolve o conteúdo protegido
- C) O Copilot pede que o usuário confirme que tem permissão e então libera
- D) O administrador recebe um alerta e libera o acesso automaticamente

**Resposta:** B — O Copilot **herda as permissões existentes** (modelo de segurança do Microsoft 365): se o usuário não tem acesso ao arquivo, o Copilot também não o usa. Não há "onipotência" (A), confirmação que burla permissão (C) ou liberação automática (D). Por isso a preparação de tenant (MS-4002/Purview) é crítica.

### Questão 8 — Preparação de tenant antes do rollout (MS-4002 / Purview)
**Pergunta:** Antes de habilitar o Copilot, o time de segurança precisa reduzir o risco de vazamento de dados sensíveis por oversharing. Qual combinação de controles deve ser priorizada?

- A) Microsoft Purview com sensitivity labels, DLP e revisão de permissões no SharePoint
- B) Apenas habilitar MFA para os administradores
- C) Bloquear todo o tráfego de rede da empresa
- D) Remover todos os sites do SharePoint para "não ter dados"

**Resposta:** A — O curso/Applied Skill **MS-4002** cobre a preparação: **sensitivity labels + Data Loss Prevention (DLP) + SharePoint Advanced Management** para mitigar oversharing, que é o maior vetor de risco com Copilot. MFA (B) é necessário mas insuficiente; bloquear rede (C) ou remover dados (D) são inviáveis.

### Questão 9 — Identidade e acesso (Entra ID / AB-900)
**Pergunta:** Quais controles de identidade a Microsoft recomenda como base para liberar o Microsoft 365 Copilot em uma organização?

- A) Conditional Access com MFA, políticas de autenticação e SSO no Microsoft Entra
- B) Apenas senhas fortes definidas em um e-mail
- C) Desativar o SSO para "aumentar a segurança"
- D) Nenhum controle — Copilot gerencia a identidade sozinho

**Resposta:** A — O AB-900 cobre **autenticação (MFA, senhas, passwordless), Conditional Access e SSO** como fundamentos do ambiente AI-enabled. Senhas em e-mail (B) é anti-padrão; desativar SSO (C) reduz segurança; "Copilot gerencia sozinho" (D) é falso — ele herda a identidade do Entra.

### Questão 10 — Privacidade dos prompts (Responsible AI / dados)
**Pergunta:** Sobre os dados enviados em prompts ao Microsoft 365 Copilot, qual afirmação está correta?

- A) Os prompts são usados para treinar os modelos fundamentais da Microsoft
- B) Os prompts são processados dentro dos limites de conformidade da organização e não são usados para treinar os modelos fundamentais
- C) Os prompts são publicados em fóruns públicos da Microsoft
- D) Os prompts podem ser acessados por qualquer administrador de outra empresa

**Resposta:** B — O Copilot mantém **limites de conformidade/data boundary** e **não usa os prompts para treinar os modelos fundamentais**. Não há treinamento com dados do cliente (A), publicação (C) ou acesso entre tenants (D). É um dos pilares de Responsible AI cobrado em AB-900 e AB-620.

---

## Questões de Agentes e Copilot Studio (AB-620, AI-103)

### Questão 11 — Agente com dados internos (RAG vs. conhecimento)
**Pergunta:** Um agente no Copilot Studio precisa responder com precisão sobre políticas internas que mudam com frequência, usando documentos atualizados da empresa. Qual abordagem está alinhada ao AB-620?

- A) Digitar todas as políticas manualmente dentro do tópico do agente
- B) Configurar uma **fonte de conhecimento** (knowledge source) com os documentos e usar RAG para ancorar as respostas
- C) Depender apenas do conhecimento de treino do modelo
- D) Usar respostas 100% livres, sem referência a fontes

**Resposta:** B — O AB-620 cobra **generative answers com fontes de conhecimento**: o agente consulta um índice/RAG dos documentos para responder ancorado, atualizando o conteúdo sem retreinar. Conteúdo digitado (A) não escala, conhecimento de treino (C) não cobre políticas privadas e respostas sem fonte (D) contrariam o padrão grounded.

### Questão 12 — Ferramentas e integração de dados (AB-620)
**Pergunta:** Um agente precisa executar uma ação (atualizar um registro) em um sistema externo e buscar dados do Dataverse. Qual prática está correta no Copilot Studio?

- A) Criar **ferramentas** (connectors, Power Automate, API/MCP) e usá-las nos tópicos do agente, com permissão adequada
- B) Embutir as credenciais do sistema externo no prompt do agente
- C) Fazer o agente gerar texto simulando a atualização
- D) Desabilitar a autorização para simplificar o acesso

**Resposta:** A — Agentes executam ações por meio de **ferramentas** (conectores, Power Automate, APIs, MCP), associadas aos tópicos, com identidade e escopo definidos. Embutir credenciais (B) viola segurança; simular (C) não atualiza nada; desabilitar autorização (D) é vulnerável.

### Questão 13 — Extensibilidade e orquestração (AB-620)
**Pergunta:** Para conectar um agente a ferramentas externas padronizadas e permitir que agentes conversem entre si, quais tecnologias o exame AB-620 espera que o candidato conheça?

- A) MCP (Model Context Protocol) e A2A (Agent-to-Agent)
- B) HTTP puro sem qualquer padronização
- C) Apenas comandos de voz
- D) Scripts de VBA antigos do Office

**Resposta:** A — O AB-620 cobre **MCP** para integração padronizada de ferramentas e o protocolo **A2A** para comunicação entre agentes (multi-agente). As demais opções não fazem parte da stack atual de extensibilidade do Copilot Studio/Foundry.

### Questão 14 — Certificação e renovação de agentes (AB-620 vs. MS-4001/MS-4002)
**Pergunta:** Um desenvolvedor quer a **certificação oficial** de construção de agentes no Copilot Studio, e ouviu falar de MS-4001, MS-4002 e AB-620. Qual é a decisão correta?

- A) Fazer o exame MS-4001, que certifica o uso do Copilot
- B) Fazer o exame MS-4002, que certifica segurança do Copilot
- C) Fazer a **AB-620 (AI Agent Builder Associate)**, a certificação de agentes do Copilot Studio; MS-4001/MS-4002 são cursos sem exame
- D) Não há certificação de agentes — basta usar o Copilot

**Resposta:** C — **AB-620** é a certificação oficial de agentes no Copilot Studio (Associate, ~US$ 165, renovação anual gratuita). **MS-4001 e MS-4002 são cursos** (sem exame de certificação). "Não há certificação" (D) é falso — AB-620 é justamente o exame de maior demanda do portfólio Copilot em 2026.

---

## Gabarito rápido

| Questão | Tema | Resposta |
|---|---|---|
| 1 | Fundamentals de Copilot (AB-900 vs. MS-900/MS-400x) | B |
| 2 | Governança de agentes (admin centers) | B |
| 3 | Copilot no Word / Microsoft Graph / permissões | B |
| 4 | Copilot no Excel (transformação de dados) | B |
| 5 | Copilot no Outlook (summarize/draft) | A |
| 6 | M365 Copilot vs. ChatGPT enterprise (Graph) | B |
| 7 | Limite por permissões existentes | B |
| 8 | Preparação de tenant (Purview/DLP/MS-4002) | A |
| 9 | Identidade e acesso (Entra ID) | A |
| 10 | Privacidade dos prompts (Responsible AI) | B |
| 11 | Agente com dados internos (RAG) | B |
| 12 | Ferramentas e integração (AB-620) | A |
| 13 | MCP e A2A (extensibilidade) | A |
| 14 | Certificação correta (AB-620 vs. MS-4001/MS-4002) | C |

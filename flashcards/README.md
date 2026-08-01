# Flashcards — Dados & IA (Anki)

Baralhos de flashcards gerados a partir dos **fatos das trilhas e bancos de questões** de
`/projetos/certificacoes/trilhas/` (questoes-*.md e trilha-*.md). Cada deck usa o modelo
**Basic** do Anki no formato de importação: `frente<TAB>verso`, uma pergunta por linha.

## Decks

| Arquivo | Conteúdo | Cards |
|---|---|---|
| `flashcards-aws.txt` | CLF-C02, AIF-C01, MLA-C01/C02, DEA-C01, AIP-C01 | 25 |
| `flashcards-azure.txt` | AZ-900, AI-901, AB-620, AI-103, AI-300, DP-900, DP-700 | 25 |
| `flashcards-gcp.txt` | CDL, Generative AI Leader, ACE, Data Practitioner, PDE, PMLE | 25 |
| `flashcards-databricks.txt` | LHF, DEA, MLA, GAIA, CEA, DEP/MLP | 25 |
| `flashcards-anthropic.txt` | CCAO-F, CCDV-F, CCAR-F, CCAR-P | 25 |
| `flashcards-copilot.txt` | AB-900, AB-620, AI-103, AB-410, AB-100 | 25 |
| `flashcards-nvidia.txt` | NCA-GENL, NCP-GENL, NCP-AAI, NCA-AIIO | 25 |
| `flashcards-ia-fundamentos.txt` | LLM, tokens, embeddings, RAG, agentes, MCP, Python, SQL | 25 |

## Como importar no Anki

1. **Baixe/instale o Anki** (gratuito): https://apps.ankiweb.net
2. Abra o Anki e vá em **Arquivo → Importar** (File → Import).
3. Selecione o arquivo `.txt` (ex.: `flashcards-aws.txt`).
4. Na janela de importação, confirme:
   - **Modelo de nota (Note Type):** `Basic`
   - **Separador de campos (Field separator):** `Tab`
   - **Tipo de texto (Text delimiter):** `Tab` (deixe como padrão)
   - **Para qual baralho (Deck):** escolha ou crie um (ex.: `Certificacoes::AWS`)
   - Marque **Permitir HTML** e **Atualizar/duplicar** conforme sua preferência
   - **Importar até:** selecione "Frente e verso" (First field is: Front)
5. Clique em **Importar**. O Anki cria um cartão para cada linha (`frente` → frente, `verso` → verso).

> Dica: importe cada arquivo em um baralho separado para revisar por provedor
> (ex.: `Certificacoes::Azure`). Você também pode marcar as tags de frente/verso após a importação.

## Como usar

- **Rotina recomendada:** 15–20 min/dia no Anki. Deixe o algoritmo de spaced repetition
  (SM-2) decidir o que revisar — as cartas que você erra voltam antes.
- **Ordem de estudo:** comece pelos decks de fundamentos gerais e da primeira certificação
  da sua trilha; depois os decks específicos de cada prova.
- **Cronograma sugerido:**
  1. `flashcards-ia-fundamentos.txt` — vocabulário base (LLM, RAG, agentes, SQL/Python).
  2. Deck da sua **1ª certificação** (ex.: AWS, Azure ou GCP) para fixar dados da prova
     (código, custo, validade, corte, duração, nº de questões).
  3. Deck de especialização (Databricks, Anthropic, Copilot, NVIDIA) quando evoluir na trilha.
- **Combinação com as trilhas:** use os flashcards para *memorização* e as trilhas
  (`/trilhas/`) + bancos de questões (`questoes-*.md`) + `simulado.html` para *compreensão
  e prática*. Flashcards nunca substituem simulados — bater 80%+ em simulados oficiais é o
  critério para agendar a prova.
- **Formato dos cards:** a frente é uma **pergunta** (ex.: "Qual serviço AWS registra
  chamadas de API para auditoria?") e o verso é a **resposta curta** (ex.: "CloudTrail").
  Cobrem: dados da prova, conceitos-chave, serviço → quando usar e erros comuns.

## Regenerar / editar

Os arquivos são texto puro com um campo por linha separado por tab. Para adicionar um card,
adicione uma linha nova no formato `Pergunta<TAB>Resposta`. **Não** use tab nem quebra de
linha dentro de um mesmo campo — isso quebra a importação no Anki.

> ⚠️ O mercado de certificações muda rápido. Os fatos foram extraídos das trilhas em
> julho/2026; confirme sempre o exam guide oficial do provedor antes de agendar.

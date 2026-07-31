# Microsoft Foundry vs Copilot Studio

**Comparativo**  
Julho 2026

---

## 1. Visão Geral

| Dimensão | Microsoft Foundry | Microsoft Copilot Studio |
|----------|------------------|------------------------|
| **Tipo** | Plataforma de desenvolvimento de IA | Plataforma de criação de copilotos |
| **Público** | Desenvolvedores de IA, engenheiros | Citizen developers, analistas de negócio |
| **Código** | SDK Python + Portal | Interface visual no/low-code |
| **Modelos** | 1.900+ (qualquer modelo) | Modelos Microsoft + OpenAI |
| **Customização** | Total (tools, MCP, código próprio) | Baseada em tópicos + Power Automate |
| **Canais** | Via SDK (qualquer app) | Teams, web, mobile, WhatsApp, etc. |
| **Integração M365** | Via API | ✅ Nativa (SharePoint, Graph, Teams) |
| **IA Generativa** | Sim (qualquer modelo) | Sim (GPT + Azure OpenAI) |
| **Agentes** | Agent Service (Responses API) | Copilotos (tópicos + actions) |
| **Governança** | Azure RBAC, VNet, CMK, Content Safety | Microsoft 365 Admin, DLP, Purview |
| **Preço** | Azure PAYG | Licença M365 + capacidade |

---

## 2. Quando usar cada um

| Cenário | Foundry | Copilot Studio |
|---------|---------|----------------|
| Criar agente customizado com modelos próprios | ✅ | ❌ |
| Integrar com M365 (Teams, SharePoint, Outlook) | ⚠️ Via API | ✅ Nativo |
| Desenvolvedor Python construindo app de IA | ✅ | ❌ |
| Citizen developer criando chatbot sem código | ❌ | ✅ |
| Precisa de 1.900+ modelos (GPT, Claude, Llama) | ✅ | ❌ |
| Agente precisa de ferramentas MCP | ✅ | ❌ |
| Agente responde perguntas sobre documentos corporativos | ✅ | ✅ |
| Governança enterprise (VNet, CMK, RBAC) | ✅ | ⚠️ Limitado |
| Deploy em canais como Teams, web | ⚠️ Manual | ✅ Nativo |

---

## 3. Resumo

- **Foundry:** Platforma para desenvolvedores construirem agentes de IA customizados com qualquer modelo, ferramentas e governança
- **Copilot Studio:** Plataforma para criar copilotos que estendem o M365 Copilot, com foco em low-code e canais como Teams
- **Não são concorrentes:** Foundry cria agentes de IA; Copilot Studio cria copilotos M365

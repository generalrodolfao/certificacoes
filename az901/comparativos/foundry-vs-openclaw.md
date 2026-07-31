# Microsoft Foundry vs OpenClaw

**Comparativo componente por componente**  
Julho 2026

---

## 1. Visão Geral

| Dimensão | Microsoft Foundry | OpenClaw |
|----------|------------------|----------|
| **Tipo** | Plataforma cloud de IA (PaaS/SaaS) | Framework open-source de agente pessoal |
| **Criado por** | Microsoft | Peter Steinberger (steipete) + comunidade |
| **Licenciamento** | Pay-per-use (Azure) | Open source (gratuito) |
| **Onde roda** | Cloud Azure (gerenciado) | Sua máquina (macOS, Linux, Windows) |
| **Modelo de entrega** | Portal + SDK + REST APIs | CLI + npm + GitHub |
| **Foco** | Construir, implantar e governar agentes e apps de IA | Assistente pessoal autônomo que age por você |
| **Modelos** | 1.900+ integrados | Qualquer modelo via API (BYO key) |
| **Público** | Desenvolvedores enterprise | Usuários finais, desenvolvedores indivíduais |
| **Site** | https://ai.azure.com | https://openclaw.ai |

---

## 2. Comparação Componente por Componente

### 2.1 Filosofia

| Aspecto | Foundry | OpenClaw |
|---------|---------|----------|
| **Abordagem** | "Platform for building AI" | "The AI that does things" |
| **Quem controla** | Azure (Microsoft gerencia) | Você (roda na sua máquina) |
| **Setup** | Criar recurso Azure + projeto | `npm i -g openclaw` + `openclaw onboard` |
| **Privacidade** | Dados na nuvem Azure (regional) | Dados no seu computador |
| **Código** | Fechado (proprietário) | Aberto (GitHub, 346k+ stars) |
| **Dependência de nuvem** | Total (requer Azure) | Mínima (só API keys dos modelos) |

### 2.2 Agentes

| Aspecto | Foundry | OpenClaw |
|---------|---------|----------|
| **Criação** | Portal (no-code) + SDK (code) | CLI + configuração + skills |
| **Persona** | Agente de IA configurado para tarefas | "Lobster" — assistente pessoal com personalidade |
| **Comunicação** | Via SDK / API | WhatsApp, Telegram, iMessage, Discord, SMS (Twilio) |
| **Proatividade** | Sob demanda (você chama) | ✅ Heartbeats, cron jobs, lembretes automáticos |
| **Memória persistente** | Integrada ao agente (conversation history) | ✅ Memória 24/7 (contexto nunca morre) |
| **Skills / Plugins** | Tool catalog + MCP | Skills (npm packages) + MCP |
| **Onboarding** | Configuração técnica | Pergunta sobre você e cria persona |
| **Code execution** | Hosted agents (código próprio) | ✅ Executa comandos, código, scripts |
| **Acesso ao computador** | ❌ | ✅ Pode controlar arquivos, navegador, terminal |

### 2.3 Modelos

| Aspecto | Foundry | OpenClaw |
|---------|---------|----------|
| **Catálogo** | 1.900+ integrados | BYO (Bring Your Own) — você escolhe a API |
| **Modelos suportados** | Microsoft, OpenAI, Anthropic, Meta, etc. | Qualquer API compatível com OpenAI (OpenRouter, Anthropic, OpenAI, etc.) |
| **Troca de modelo** | Seleção no catálogo | Configuração no `~/.openclaw/config` |
| **Custo** | Incluso no Azure PAYG | Você paga seu próprio provider |
| **Proxy** | ❌ | ✅ Pode rotear via GitHub Copilot, OpenRouter, etc. |

### 2.4 Ferramentas e Integrações

| Aspecto | Foundry | OpenClaw |
|---------|---------|----------|
| **E-mail** | ❌ | ✅ Gmail, Outlook (ler, enviar, organizar) |
| **Calendário** | ❌ | ✅ Google Calendar, Outlook Calendar |
| **Arquivos** | Project assets (upload) | ✅ Sistema de arquivos local |
| **Navegador** | ❌ | ✅ Controle de navegador |
| **Código** | AI Toolkit (VS Code) | ✅ Claude Code, Codex, terminal |
| **APIs externas** | Via MCP / tool catalog | ✅ Skills + MCP + HTTP |
| **Redes sociais** | ❌ | ✅ X/Twitter, etc. |
| **Whoop / saúde** | ❌ | ✅ (exemplo real de integração) |
| **IoT** | ❌ | ✅ (exemplo: air purifier) |
| **Phone calls** | ❌ | ✅ Twilio (voz) |

### 2.5 RAG e Conhecimento

| Aspecto | Foundry | OpenClaw |
|---------|---------|----------|
| **Vector store** | Azure AI Search (integrado) | Memória persistente local |
| **Knowledge bases** | Knowledge + Foundry IQ | Arquivos locais + memória |
| **Indexação** | Content Understanding | Leitura de arquivos + conversas |
| **Multi-fontes** | Documentos, imagens, áudio, vídeo | Arquivos, e-mails, chat history, código |

### 2.6 Observabilidade

| Aspecto | Foundry | OpenClaw |
|---------|---------|----------|
| **Tracing** | ✅ Built-in | ❌ Logs locais |
| **Monitoramento** | ✅ Azure Monitor | ❌ DIY |
| **Avaliações** | ✅ Built-in | ❌ |
| **Debugging** | Portal + SDK logs | Logs do terminal |

### 2.7 Segurança e Governança

| Aspecto | Foundry | OpenClaw |
|---------|---------|----------|
| **RBAC** | ✅ Azure RBAC | ❌ (single user) |
| **Network isolation** | ✅ Private Link, VNet | ✅ Roda local (sem rede necessária) |
| **CMK** | ✅ Azure Key Vault | ❌ (chaves no ~/.openclaw) |
| **Audit** | ✅ Azure Policy | ❌ |
| **Compliance** | FedRAMP, HIPAA, SOC | ❌ |
| **Sandbox** | Container isolation | Microsoft Execution Containers (Windows) |

---

## 3. Diferenças Estratégicas

### O que Foundry faz que OpenClaw não faz

| Capacidade | Foundry | OpenClaw |
|------------|---------|----------|
| 1.900+ modelos integrados | ✅ | ❌ (BYO) |
| Serviços gerenciados (Speech, Vision, Language) | ✅ | ❌ |
| Content Understanding multi-modal | ✅ | ❌ |
| RBAC / Network isolation enterprise | ✅ | ❌ |
| Avaliações de agente built-in | ✅ | ❌ |
| Portal web completo | ✅ | ❌ (CLI + apps complementares) |
| Multi-team com projetos isolados | ✅ | ❌ (single user) |

### O que OpenClaw faz que Foundry não faz

| Capacidade | OpenClaw | Foundry |
|------------|----------|---------|
| Assistente pessoal proativo (cron, heartbeat) | ✅ | ❌ |
| Comunicação via WhatsApp/Telegram/iMessage | ✅ | ❌ |
| Roda localmente (privacidade total) | ✅ | ❌ |
| Acesso ao computador (arquivos, navegador, terminal) | ✅ | ❌ |
| Código aberto (346k+ stars no GitHub) | ✅ | ❌ |
| Controle de e-mail, calendário, redes sociais | ✅ | ❌ |
| Phone calls via Twilio | ✅ | ❌ |
| Instalação em 5 minutos | ✅ | ❌ (requer setup Azure) |
| BYO model (qualquer API) | ✅ | ❌ (catálogo fixo) |
| Persona conversacional (onboarding perguntando sobre você) | ✅ | ❌ |

---

## 4. Tabela de equivalência

| Conceito | Foundry | OpenClaw |
|----------|---------|----------|
| Propósito | Build AI apps | Personal AI assistant |
| Agente | Agent (portal/SDK) | Lobster (CLI + chat) |
| Ferramentas | Tool catalog + MCP | Skills (npm) + MCP |
| Memória | Conversation history | Memória persistente 24/7 |
| Modelo | Catálogo (1.900+) | BYO (qualquer API) |
| Deploy | Cloud Azure | Sua máquina |
| Portal | ai.azure.com | CLI + Companion App |
| SDK | `azure-ai-projects` | npm package + CLI |
| Comunicação | API REST | WhatsApp, Telegram, iMessage, Discord |
| Proatividade | ❌ | Heartbeats, cron, reminders |
| Custo | PAYG Azure | Grátis (open source) + custo do modelo |

---

## 5. Quando usar cada um

### Use Foundry quando:

- Você está **construindo aplicações de IA** para sua empresa/clientes
- Precisa de **infraestrutura gerenciada** (não quer rodar na sua máquina)
- Requer **governança enterprise** (RBAC, compliance, network isolation)
- Precisa de **serviços gerenciados** (Speech, Vision, Language, Content Understanding)
- Está estudando para **AI-901** (Foundry é 55-60% da prova)

### Use OpenClaw quando:

- Quer um **assistente pessoal** que realmente age (e-mails, calendário, arquivos)
- Prefere **código aberto** e rodar localmente
- Quer conversar com seu agente via **WhatsApp/Telegram/iMessage**
- Precisa de **proatividade** (cron jobs, heartbeats, lembretes)
- É um **desenvolvedor individual** (não enterprise)

### Use ambos juntos:

- **Foundry** para construir e deployar agentes enterprise
- **OpenClaw** como seu assistente pessoal que usa modelos do Foundry via API

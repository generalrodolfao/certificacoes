# Labs Conceituais — CCAO-F (educacionais, não-técnicos)

> **Prova:** Claude Certified Associate — Foundations (CCAO-F) · **US$ 99** · **60 questões** · **120 min** · aprovação **720/1000** · **Pearson VUE** (online proctored ou centro de testes) · **validade 12 meses** (renovação gratuita, sem proctor, no Partner Academy) · badge **Credly** · público **não-técnico**.

> O exame **CCAO-F** é **não-técnico**: nenhuma questão pede código ou API. Estes labs existem apenas para **fixar conceitos** de forma visual e interativa — rode-os com `python3 <arquivo>` e leia a saída como material de revisão.

## Como usar

```bash
python3 labs/claude-models.py       # Tabela de modelos × quando usar (fixa o domínio 3)
python3 labs/prompt-basics.py       # Estrutura de prompts com placeholders de API (fixa o domínio 1)
python3 labs/responsible-ai.py      # Checklist ASL / IA responsável (fixa o domínio 6)
python3 labs/use-cases.py           # Cenários de uso de Claude no trabalho (fixa os domínios 4 e 5)
```

## Arquivos

| Arquivo | Domínio da prova | O que fixa |
|---------|------------------|------------|
| `claude-models.py` | D3 — Product and Model Selection (12%) | Tabela ASCII Haiku/Sonnet/Opus/Fable + regras de decisão |
| `prompt-basics.py` | D1 — Prompting and Task Execution (14%) | Padrão CRaFF, few-shot, formatos — com placeholders de chamada de API como ilustração |
| `responsible-ai.py` | D6 — Governance, Risk and Responsible Use (15%) | Checklist ASL, anonimização de dados, Constitutional AI, quando escalar a humano |
| `use-cases.py` | D4 e D5 — Workflow Integration (16%) + Configuration (12%) | Cenários resumo/análise/redação e o papel do Claude Projects |

> **Atenção:** os trechos de "API" nos scripts são **ilustrativos** (placeholders). Na prova, a CCAO-F não cobra código — saber **o que é** token, contexto, RAG, Project e modelo certo é o que cai.

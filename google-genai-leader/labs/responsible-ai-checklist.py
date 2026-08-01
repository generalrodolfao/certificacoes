# -*- coding: utf-8 -*-
"""Lab 3 — Responsible AI + SAIF (Domínio 4: Estratégia/Responsável, ~15%)

Objetivo: fixar os 7 princípios de IA da Google, os 6 do SAIF e a associação
risco → mitigação. A prova cobra responsável como parte de TODOS os domínios.

Como usar:
  1. Responda as questões abaixo no editor (escolha a letra).
  2. Rode `python3 responsible-ai-checklist.py` para validar.
  3. Confira as explicações em RESPOSTAS no fim do arquivo.
"""

QUESTIONS = [
    {
        "q": "Um assistente de contratação usa IA para triar currículos e "
             "mostrou resultados desproporcionais entre grupos demográficos. "
             "Qual princípio da Google foi violado?",
        "options": ["A. Privacidade por design",
                    "B. Evitar criar/acentuar viés injusto (fairness)",
                    "C. Excelência científica",
                    "D. Segurança em primeiro lugar"],
        "answer": "B",
        "explain": ("Viés injusto entre grupos é a violação de fairness — um "
                    "dos 7 princípios de IA da Google."),
    },
    {
        "q": "A plataforma de atendimento precisa detectar e responder a "
             "respostas erradas do modelo continuamente. Qual princípio do "
             "SAIF descreve isso?",
        "options": ["A. Expandir fundamentos fortes de segurança",
                    "B. Estender detecção e resposta (monitoramento)",
                    "C. Contextualizar riscos para o negócio",
                    "D. Harmonizar controles de plataforma"],
        "answer": "B",
        "explain": ("SAIF: 'estender detecção e resposta' = monitorar a IA em "
                    "produção e reagir a anomalias."),
    },
    {
        "q": "Um sistema jurídico terá dados altamente sensíveis de clientes. "
             "A prioridade número um na estratégia deve ser:",
        "options": ["A. Máximo de criatividade do modelo",
                    "B. Privacidade, controle de acesso e governança dos "
                    "dados desde o início",
                    "C. Lançar rápido e corrigir depois",
                    "D. Usar somente modelos proprietários de texto"],
        "answer": "B",
        "explain": ("Dados sensíveis exigem privacy by design e controles de "
                    "acesso — princípio central do Responsible AI (e LGPD no "
                    "Brasil)."),
    },
    {
        "q": "Sobre riscos de segurança específicos de GenAI, qual NÃO é um "
             "risco típico que o SAIF aborda?",
        "options": ["A. Injeção de prompt (prompt injection)",
                    "B. Vazamento de dados via contexto do modelo",
                    "C. Redução do número de tokens",
                    "D. Saídas nocivas ou usos indevidos"],
        "answer": "C",
        "explain": ("Riscos GenAI incluem injeção de prompt, vazamento de "
                    "dados, saídas nocivas e viés. 'Reduzir tokens' é um "
                    "ajuste técnico de custo, não um risco de segurança."),
    },
    {
        "q": "O time quer implantar GenAI com um quadro de governança. Qual "
             "sequência melhor representa a abordagem do SAIF + Responsible AI?",
        "options": ["A. Implementar controles depois de lançar em produção",
                    "B. Avaliar riscos, definir princípios/controles antes do "
                    "piloto e monitorar continuamente",
                    "C. Evitar avaliação humana para não atrasar o lançamento",
                    "D. Padronizar uma única política para todas as regiões "
                    "sem ajuste de contexto"],
        "answer": "B",
        "explain": ("Responsible AI é contínuo: avalie riscos cedo, governe "
                    "desde o início e monitore em produção."),
    },
    {
        "q": "Qual dos itens abaixo é um dos 6 princípios do SAIF "
             "(Google Secure AI Framework)?",
        "options": ["A. Usar exclusivamente modelos do Google",
                    "B. Expandir fundamentos fortes de segurança",
                    "C. Reduzir o número de parâmetros do modelo",
                    "D. Garantir resposta em menos de 100ms"],
        "answer": "B",
        "explain": ("Os 6 do SAIF: (1) expandir fundamentos de segurança, "
                    "(2) estender detecção/resposta, (3) automatizar defesas, "
                    "(4) harmonizar controles de plataforma, (5) adaptar "
                    "controles aos riscos de IA, (6) contextualizar riscos ao "
                    "negócio."),
    },
]

# -------- Runner de validação (não precisa editar) --------
def main():
    score = 0
    for i, item in enumerate(QUESTIONS, 1):
        print(f"\nQuestão {i}: {item['q']}")
        for opt in item["options"]:
            print(f"  {opt}")
        resposta = input("Sua resposta (A/B/C/D): ").strip().upper()
        if resposta == item["answer"]:
            score += 1
            print("  ✔ Correto!")
        else:
            print(f"  ✘ Errado. Resposta: {item['answer']}.")
        print(f"  Explicação: {item['explain']}")
    total = len(QUESTIONS)
    print(f"\n=== Resultado: {score}/{total} ({score*100//total}%) ===")
    if score * 100 // total >= 70:
        print("Aprovado! Responsável AI é transversal a todos os domínios da prova.")
    else:
        print("Reveja a seção de Responsible AI em material-de-estudo.md.")


if __name__ == "__main__":
    main()

# =========================== RESPOSTAS ===========================
# 1. B — Fairness (viés injusto entre grupos).
# 2. B — SAIF: estender detecção e resposta (monitoramento).
# 3. B — Privacidade, controle de acesso e governança desde o início.
# 4. C — "Reduzir tokens" não é risco de segurança GenAI.
# 5. B — Avaliar riscos + governança antes do piloto + monitoramento.
# 6. B — Expandir fundamentos fortes de segurança (1º princípio do SAIF).

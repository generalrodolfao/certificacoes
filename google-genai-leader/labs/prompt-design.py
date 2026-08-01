# -*- coding: utf-8 -*-
"""Lab 1 — Design de Prompts (Domínio 1: Fundamentos de GenAI, ~30%)

Objetivo: fixar temperature, tokens, zero/few-shot, chain-of-thought e
grounding — os conceitos que a prova cobra via cenários.

Como usar:
  1. Responda as 6 questões abaixo no seu editor (escolha a letra).
  2. Rode `python3 prompt-design.py` para validar suas respostas.
  3. Compare com as explicações em RESPOSTAS no fim do arquivo.

Observação: a prova é de múltipla escolha; este lab simula o mesmo formato.
"""

QUESTIONS = [
    {
        "q": "Uma equipe quer gerar descrições de produto para um e-commerce "
             "com tom criativo e variações diferentes a cada execução. Qual "
             "ajuste de parâmetro é o mais indicado?",
        "options": ["A. Diminuir a temperature para 0",
                    "B. Aumentar a temperature (ex.: 0.7–1.0)",
                    "C. Reduzir o número de tokens máximos de saída",
                    "D. Usar um contexto maior de entrada"],
        "answer": "B",
        "explain": ("Temperature ALTA favorece criatividade e variedade. "
                    "Temperature baixa (0) torna a saída consistente/factual."),
    },
    {
        "q": "O assistente de suporte começou a 'inventar' políticas de "
             "reembolso que não existem. Qual técnica MITIGA diretamente esse "
             "comportamento de alucinação?",
        "options": ["A. Fine-tuning com mais exemplos",
                    "B. Aumentar a temperature do modelo",
                    "C. Grounding com as políticas oficiais da empresa",
                    "D. Reduzir a janela de contexto"],
        "answer": "C",
        "explain": ("Grounding ancora o modelo em fontes confiáveis (a base de "
                    "políticas), reduzindo alucinação. Fine-tuning pode ajudar "
                    "no tom, mas grounding é a técnica direta para fidelidade "
                    "a fatos/documentos."),
    },
    {
        "q": "O time quer que o modelo responda no formato padronizado "
             "'Título | Descrição | Tags' com 2 exemplos no prompt antes do "
             "pedido real. Que técnica é essa?",
        "options": ["A. Zero-shot prompting",
                    "B. Few-shot prompting",
                    "C. Chain-of-thought",
                    "D. Embeddings"],
        "answer": "B",
        "explain": ("Few-shot: fornecer exemplos no prompt para orientar o "
                    "formato/saída. Zero-shot é sem exemplos; chain-of-thought "
                    "pede raciocínio passo a passo."),
    },
    {
        "q": "Um problema de matemática lógica falha porque o modelo responde "
             "direto o resultado. Qual adição ao prompt costuma melhorar a "
             "assertividade?",
        "options": ["A. Pedir para 'pensar passo a passo' (chain-of-thought)",
                    "B. Reduzir a janela de contexto",
                    "C. Diminuir os tokens de saída",
                    "D. Usar temperatura mais alta"],
        "answer": "A",
        "explain": ("Chain-of-thought força o raciocínio intermediário e "
                    "melhora acurácia em tarefas de raciocínio/matemática."),
    },
    {
        "q": "O modelo não conhece um produto lançado esta semana. A causa "
             "provável e a correção mais adequada são, respectivamente:",
        "options": ["A. Viés do modelo / fine-tuning",
                    "B. Knowledge cutoff / grounding com fontes atuais",
                    "C. Context window / redução de tokens",
                    "D. Alucinação / temperature baixa"],
        "answer": "B",
        "explain": ("O modelo tem conhecimento limitado no treino (knowledge "
                    "cutoff). Grounding com dados atuais (ex.: Google Search, "
                    "site oficial) resolve eventos recentes."),
    },
    {
        "q": "Sobre tokens e janela de contexto, qual afirmação é VERDADEIRA?",
        "options": ["A. Tokens são palavras inteiras e não afetam custo",
                    "B. A janela de contexto limita a entrada do modelo por "
                    "chamada (Gemini 1.5/2.5: até ~1M tokens)",
                    "C. Aumentar tokens de saída sempre melhora a qualidade",
                    "D. Janela de contexto só se aplica a imagens"],
        "answer": "B",
        "explain": ("Context window = limite de entrada por chamada; modelos "
                    "Gemini 1.5/2.5 suportam até ~1M tokens (livros inteiros). "
                    "Tokens afetam custo e são menores que palavras."),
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
        print("Aprovado no lab. Na prova, domine também grounding x fine-tuning x RAG.")
    else:
        print("Revise a seção 3 de material-de-estudo.md antes de refazer.")


if __name__ == "__main__":
    main()

# =========================== RESPOSTAS ===========================
# 1. B — Temperature alta (criatividade/variedade).
# 2. C — Grounding com políticas oficiais (alucinação).
# 3. B — Few-shot prompting (exemplos no prompt).
# 4. A — Chain-of-thought (raciocínio passo a passo).
# 5. B — Knowledge cutoff → grounding com fontes atuais.
# 6. B — Context window limita a entrada; Gemini 1.5/2.5 chegam a ~1M tokens.

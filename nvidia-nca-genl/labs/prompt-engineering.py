"""Lab 2 — Prompt Engineering: zero-shot, few-shot, chain-of-thought.

Estruturas de prompt prontas para estudar e usar. Sem chamadas reais a
modelo: use os placeholders (LLM_CLIENT) com qualquer API/biblioteca
(ex.: Hugging Face transformers, OpenAI, NIM).

Fixa o dominio Core ML/AI (30%) da NCA-GENL:
- zero-shot, few-shot, chain-of-thought, system prompt, saída estruturada
- temperature/top-p e o efeito na geracao
"""

# Placeholder: troque por seu cliente de LLM (ex.: pipeline do transformers).
def llm_generate(prompt: str, temperature: float = 0.2) -> str:
    """Simula a resposta de um LLM (didatico). Em producao, chame seu modelo."""
    print(f"  [LLM prompt] temperature={temperature} | tokens={len(prompt.split())}")
    return "(resposta simulada do modelo - troque pelo seu cliente LLM)"


# 1) ZERO-SHOT: instrucao direta, sem exemplos.
def zero_shot(exemplo_texto: str) -> str:
    prompt = f"""
Classifique o sentimento do texto abaixo como POSITIVO, NEGATIVO ou NEUTRO.
Responda apenas com o rotulo.

Texto: "{exemplo_texto}"
Sentimento:"""
    return llm_generate(prompt)


# 2) FEW-SHOT: alguns exemplos (texto -> rotulo) para fixar formato/comportamento.
def few_shot(exemplo_texto: str) -> str:
    prompt = f"""
Classifique o sentimento do texto. Responda apenas com o rotulo.

Texto: "O produto chegou antes do prazo, excelente!" -> POSITIVO
Texto: "Atendimento pessimo, nao recomendo." -> NEGATIVO
Texto: "Recebi o pedido ontem." -> NEUTRO

Texto: "{exemplo_texto}"
Sentimento:"""
    return llm_generate(prompt)


# 3) CHAIN-OF-THOUGHT (CoT): "pense passo a passo" melhora raciocinio multi-step.
def chain_of_thought(problema: str) -> str:
    prompt = f"""
Resolva o problema passo a passo, explicando seu raciocinio em cada etapa.

Problema: {problema}

Passo 1:"""
    return llm_generate(prompt)


# 4) SYSTEM PROMPT: persona/regras validas para toda a conversa.
def system_prompt(mensagem_usuario: str) -> str:
    system = "Voce e um assistente tecnico de uma loja. Responda em PT-BR, de forma objetiva, e nunca invente informacoes de preco."
    prompt = f"{system}\n\nUsuario: {mensagem_usuario}\nAssistente:"
    return llm_generate(prompt)


def main() -> None:
    print("=" * 60)
    print("1) ZERO-SHOT (sem exemplos)")
    print(zero_shot("A entrega atrasou dois dias."))
    print()

    print("2) FEW-SHOT (com exemplos de formato)")
    print(few_shot("O suporte resolveu meu problema em minutos."))
    print()

    print("3) CHAIN-OF-THOUGHT (raciocinio passo a passo)")
    print(chain_of_thought("Um trem sai as 8h e viaja a 90 km/h. Outro sai as 9h a 120 km/h. Quando alcanca o primeiro?"))
    print()

    print("4) SYSTEM PROMPT (persona + regras)")
    print(system_prompt("Qual o preco do notebook da promocao?"))
    print()

    # ===== Fato que cai na prova =====
    print("=" * 60)
    print("DICAS DE PROVA (prompt engineering):")
    print("  - Zero-shot: tarefa direta, sem exemplos (mais simples).")
    print("  - Few-shot: inclui exemplos -> controla formato e comportamento.")
    print("  - CoT: 'pense passo a passo' -> melhor em matematica/raciocinio.")
    print("  - System prompt: persona e regras para toda a conversa.")
    print("  - Saida estruturada / function calling: formato fixo para codigo.")
    print("  - Temperature alta = criativo/aleatorio; baixa = deterministico.")
    print("  - RAG injeta conhecimento no prompt (nao altera pesos do modelo).")
    print("=" * 60)


if __name__ == "__main__":
    main()

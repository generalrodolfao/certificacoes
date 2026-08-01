#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CCAO-F · Lab: prompt-basics.py
Fixar o dominio "Prompting and Task Execution" (14%).
Mostra a estrutura de um prompt bom (padrao CRaFF) e um exemplo de
chamada de API COM PLACEHOLDERS - apenas ilustrativo, a prova nao cobra codigo.
Rode: python3 prompt-basics.py
"""

# Padrao CRaFF: Contexto + Relevancia (papel/tarefa) + Formato + Fontes/restricoes
EXEMPLO_BOM = {
    "sistema": "Voce e um analista de comunicacao interna.",
    "contexto": "A empresa lancara um novo produto de IA para o time comercial.",
    "tarefa": "Escreva um e-mail interno de anuncio.",
    "restricoes": "Tom formal, no maximo 120 palavras, sem jargao tecnico.",
    "formato": "Assunto + 3 paragrafos curtos.",
}


def prompt_montado(p: dict) -> str:
    """Concatena as partes do prompt como um system + user message."""
    return f"[SISTEMA] {p['sistema']}\n[USUARIO] {p['contexto']} {p['tarefa']} " \
           f"Restricoes: {p['restricoes']} Formato: {p['formato']}"


def exemplo_api_placeholder() -> str:
    """Exemplo ilustrativo de chamada de API (placeholders, NAO roda de verdade).
    Usado so para voce entender para onde vao system prompt e prompt do usuario.
    """
    return (
        "POST /v1/messages\n"
        "{\n"
        '  "model": "<MODELO_AQUI>",          # ex.: claude-sonnet-5\n'
        '  "max_tokens": 1024,                # limite de saida (tokens)\n'
        '  "temperature": 0.2,                # baixo = saida mais consistente\n'
        '  "system": "<INSTRUCOES_PERSISTENTES>",  # papel + regras\n'
        '  "messages": [\n'
        '    {"role": "user", "content": "<SEU_PROMPT_COM_CONTEXTO>"}\n'
        "  ]\n"
        "}\n"
    )


def main() -> None:
    print("=" * 72)
    print("PROMPT BASICS — estrutura de um prompt confiavel (CCAO-F, dominio 1)")
    print("=" * 72)
    print("\nPADRAO CRaFF (memorize):")
    print("  C - Contexto:       o cenario em que a tarefa acontece")
    print("  R - Relevancia:     papel + tarefa especifica")
    print("  F - Formato:        como a resposta deve vir (bullets, secoes...)")
    print("  F - Fontes/Restric: o que pode, o que nao pode, o tamanho")
    print()
    print("EXEMPLO MONTADO (e-mail interno):")
    print("  " + prompt_montado(EXEMPLO_BOM))
    print()
    print("FEW-SHOT (consistencia): incluir 1-3 exemplos de bom resultado no prompt")
    print("  -> e a resposta para 'como gerar quizes sempre no mesmo formato?'")
    print()
    print("COMO A API RECEBE ISSO (ilustrativo, com placeholders):")
    print(exemplo_api_placeholder())
    print("O que observar: temperature baixa = consistencia; max_tokens = teto de saida;")
    print("system = instrucoes persistentes (equivalente ao Project no app).")
    print()
    print("PEGADINHA DE PROVA: saida vaga? -> ADICIONE contexto/palavras/fonte e formato,")
    print("NAO 'peça capricho' nem troque de modelo sem necessidade.")
    print("=" * 72)


if __name__ == "__main__":
    main()

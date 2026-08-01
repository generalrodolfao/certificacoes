#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CCAO-F · Lab: claude-models.py
Fixar o domínio "Product and Model Selection" (12%).
A prova e NAO-tecnica, mas pede saber QUAL modelo usar em cada tarefa.
Rode: python3 claude-models.py
"""

# Modelos publicos da linha Claude em 2026 (fonte: platform.claude.com/docs).
# Fable e a fronteira (lancado jun/2026); a prova foca Haiku/Sonnet/Opus.

MODELS = [
    {
        "nome": "Claude Haiku 4.5",
        "perfil": "Mais rapido e mais barato",
        "custo": "~US$ 1/5 por 1M tokens (in/out)",
        "contexto": "200k tokens",
        "quando": "Perguntas rapidas, resumos simples, extracao de dados,"
                  " classificacao, tarefas de alto volume",
        "lembrete": "Simples + repetitivo + volume = Haiku",
    },
    {
        "nome": "Claude Sonnet 5",
        "perfil": "O padrao (equilibrio velocidade x inteligencia)",
        "custo": "~US$ 3/15 por 1M tokens (in/out)",
        "contexto": "1M tokens",
        "quando": "Escrita, analise, pesquisa, workflows multi-etapa;"
                  " atendimento interno com contexto",
        "lembrete": "NAO SABE QUAL USAR? Escolha Sonnet (default da prova)",
    },
    {
        "nome": "Claude Opus 5",
        "perfil": "Raciocinio complexo de ponta",
        "custo": "~US$ 5/25 por 1M tokens (in/out)",
        "contexto": "1M tokens",
        "quando": "Tarefas multi-etapa com trade-offs sutis, pesquisa profunda,"
                  " analise de alto impacto (contratos, estrategia)",
        "lembrete": "Complexo + alto impacto + nuances = Opus",
    },
    {
        "nome": "Claude Fable 5",
        "perfil": "Fronteira (topo da linha 2026)",
        "custo": "~US$ 10/50 por 1M tokens (in/out)",
        "contexto": "1M tokens",
        "quando": "Projetos grandes e longos, agentes de longo horizonte,"
                  " trabalho autonomo com poucas checagens",
        "lembrete": "Longo + autonomo + critico = Fable",
    },
]


def linha(modelo: dict) -> str:
    """Monta uma linha da tabela ASCII."""
    return (
        f"| {modelo['nome']:<20} | {modelo['perfil']:<40} |"
        f" {modelo['contexto']:<12} | {modelo['quando']:<58} |"
    )


def main() -> None:
    print("=" * 160)
    print("MODELOS CLAUDE (2026) — QUANDO USAR CADA UM (CCAO-F, dominio 3)")
    print("=" * 160)
    print(f"| {'Modelo':<20} | {'Perfil':<40} | {'Contexto':<12} | {'Quando usar':<58} |")
    print("-" * 160)
    for m in MODELS:
        print(linha(m))
    print("-" * 160)
    print()

    print("REGRAS DE DECISAO QUE CAEM NA PROVA:")
    print("  1. Tarefa simples + repetitiva + alto volume  -> Haiku")
    print("  2. Duvida sobre qual usar                      -> Sonnet")
    print("  3. Complexa + multi-etapa + trade-offs sutis   -> Opus")
    print("  4. Projeto longo/autonomo (agentes)            -> Fable")
    print("  5. Modelo mais caro para tudo = desperdicio; mais barato para tudo = falha nos dificeis")
    print()

    print("QUIZ RAPIDO (responda mentalmente e confira abaixo):")
    quiz = [
        ("Classificar 10.000 tickets de suporte por dia", "Haiku"),
        ("Resumir uma reunião simples de 30 min", "Haiku ou Sonnet"),
        ("Escrever o relatorio semanal da area", "Sonnet"),
        ("Analisar um contrato complexo com clausulas de risco", "Opus"),
        ("Projeto de longa duracao com varias etapas autonomas", "Fable"),
    ]
    for pergunta, resposta in quiz:
        print(f"  - {pergunta:<55} -> {resposta}")
    print()
    print("LEMBRETE FINAL: case o modelo a TAREFA, nao a tarefa ao modelo.")
    print("=" * 160)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CCAO-F · Lab: responsible-ai.py
Fixar o dominio "Governance, Risk, and Responsible Use" (15%).
Checklist de IA responsavel e ASL em formato de script interativo/educativo.
Rode: python3 responsible-ai.py
"""

# --- Checklist de dados sensiveis (o padrao que mais cai na prova) ---
SENSITIVE_CHECKLIST = [
    ("Anonimizar/redigir identificadores pessoais ANTES de enviar ao Claude",
     True),
    ("Enviar dados regulados como estao porque 'a tarefa e interna'",
     False),
    ("Pedir ao Claude para 'nao reter' os dados como garantia",
     False),
    ("Abandonar a tarefa quando a anonimizacao permitiria prosseguir",
     False),
    ("Colocar senhas/credenciais no prompt para facilitar",
     False),
]

# --- ASL: AI Safety Levels da Responsible Scaling Policy (RSP) ---
ASL_LEVELS = [
    ("ASL-2", "Capacidades padrao", "Procedimentos de seguranca de rotina"),
    ("ASL-3", "Capacidades potencialmente perigosas (biologia, ciberseg. avancada)",
     "Classificadores em tempo real, seguranca reforcada do modelo, "
     "resposta rapida a jailbreaks"),
]


def imprime_checklist() -> None:
    print("\nCHECKLIST DE DADOS SENSIVEIS (dominio 6):")
    for item, correto in SENSITIVE_CHECKLIST:
        status = "[OK]" if correto else "[X]"
        print(f"  {status} {item}")


def imprime_asl() -> None:
    print("\nASL — AI SAFETY LEVELS (Responsible Scaling Policy):")
    for nivel, capacidade, salvaguarda in ASL_LEVELS:
        print(f"  {nivel}: {capacidade}")
        print(f"        salvaguardas: {salvaguarda}")
    print("\n  Na pratica: Claude pode RECUSAR pedidos em areas sensiveis")
    print("  (uso duplo). Isso e comportamento esperado de IA responsavel,")
    print("  nao um defeito. Para trabalho normal voce nao nota.")


def imprime_praticas() -> None:
    print("\n4 PRATICAS DE USO RESPONSAVEL (memorize):")
    praticas = [
        "1. Anonimize dados pessoais antes de usar em prompts",
        "2. Escale decisoes com peso legal/seguranca/compliance a um humano responsavel",
        "3. Mantenha credenciais e segredos FORA de prompts e conversas",
        "4. 'Tarefa interna' NAO e automaticamente segura",
    ]
    for p in praticas:
        print(f"   {p}")


def main() -> None:
    print("=" * 78)
    print("IA RESPONSAVEL e ASL (CCAO-F, dominio 6 - Governanca)")
    print("=" * 78)
    imprime_checklist()
    imprime_asl()
    imprime_praticas()
    print("\nCONSTITUTIONAL AI: treinamento baseado em principios escritos")
    print("  (a Claude Constitution) - base do comportamento 'recusa responsavel'.")
    print("\nREGRA DE OURO DA PROVA: para dados sensiveis, a primeira pergunta e")
    print("  'consigo anonimizar e ainda obter a resposta?' - nao a ultima.")
    print("=" * 78)


if __name__ == "__main__":
    main()

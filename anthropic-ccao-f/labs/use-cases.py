#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CCAO-F · Lab: use-cases.py
Fixar os dominios "Workflow Integration and Solution Design" (16%) e
"Configuration and Knowledge Management" (12%).
Cenarios de uso de Claude no trabalho: resumo, analise, redacao - e quando usar.
Rode: python3 use-cases.py
"""

# Cada cenario: tarefa de trabalho, modelo sugerido, se exige revisao humana e o "porque"
CENARIOS = [
    {
        "tarefa": "Resumir a ata de uma reuniao (decisoes, pendencias, responsaveis)",
        "modelo": "Haiku ou Sonnet",
        "revisao": "Sim, se a ata e formal",
        "porque": "Extracao de informacao e tarefa leve; revisao garante fidelidade",
    },
    {
        "tarefa": "Analisar um contrato e destacar clausulas de risco",
        "modelo": "Opus",
        "revisao": "SEMPRE - conferir datas, valores e clausulas na fonte",
        "porque": "Alto impacto; hallucination de numeros/citacoes e risco real",
    },
    {
        "tarefa": "Rascunhar e-mails e propostas no tom da empresa",
        "modelo": "Sonnet",
        "revisao": "Sim, antes de enviar",
        "porque": "Tarefa de escrita padrao; humano valida tom e conteudo",
    },
    {
        "tarefa": "Classificar volume alto de tickets por categoria",
        "modelo": "Haiku",
        "revisao": "Auditoria por amostragem",
        "porque": "Repetitiva e de alto volume; velocidade e custo importam",
    },
    {
        "tarefa": "FAQ interno respondendo com base na base de conhecimento",
        "modelo": "Sonnet + Project com fontes",
        "revisao": "Sim, no conteudo publicado",
        "porque": "Requer dados proprios: RAG/Project com knowledge sources",
    },
    {
        "tarefa": "Relatorio gerencial semanal em formato padrao",
        "modelo": "Sonnet",
        "revisao": "Sim, conferir numeros",
        "porque": "Formato repetivel + instrucoes persistentes (Project)",
    },
]


def main() -> None:
    print("=" * 100)
    print("CLAUDE NO TRABALHO — cenarios de uso (CCAO-F, dominios 4 e 5)")
    print("=" * 100)
    for i, c in enumerate(CENARIOS, 1):
        print(f"\nCENARIO {i}: {c['tarefa']}")
        print(f"   Modelo sugerido : {c['modelo']}")
        print(f"   Revisao humana  : {c['revisao']}")
        print(f"   Por que         : {c['porque']}")
    print()
    print("-" * 100)
    print("CLAUDE PROJECTS (dominio 5): espaco de trabalho com")
    print("  * instrucoes customizadas persistentes (system prompt do projeto)")
    print("  * knowledge sources (arquivos anexados que Claude usa como referencia)")
    print("  => 'Como garantir consistencia/terminologia?' -> Project, nao prompt avulso")
    print()
    print("QUANDO NAO USAR CLAUDE (governanca):")
    print("  - dados regulados sem anonimizacao")
    print("  - decisoes de compliance/legal sem humano responsavel")
    print("  - conteudo enganoso, difamatorio ou perigoso")
    print()
    print("PADRAO DE PROVA (workflow): decompor o processo em etapas, definir")
    print("entrada/saida, rodar piloto com revisao humana. NUNCA automatizar")
    print("decisao de alto impacto sem humano nem trocar tudo de uma vez sem teste.")
    print("=" * 100)


if __name__ == "__main__":
    main()

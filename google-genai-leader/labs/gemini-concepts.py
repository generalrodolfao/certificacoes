# -*- coding: utf-8 -*-
"""Lab 4 — Conceitos Gemini e Ofertas do Google (Domínio 2: ~35%)

Objetivo: fixar o "job" de cada produto e a hierarquia de modelos Gemini.
Este é o domínio mais pesado da prova (35%) e o que mais reprova por confundir
nomes — especialmente após o rename do Next '26 (Vertex AI → Agent Platform).

Como usar:
  1. Responda as questões no editor (escolha a letra).
  2. Rode `python3 gemini-concepts.py` para validar.
  3. Confira as explicações em RESPOSTAS no fim do arquivo.
"""

QUESTIONS = [
    {
        "q": "A empresa quer um chatbot de atendimento que responda com base "
             "nas políticas e no FAQ da própria empresa, sem escrever código. "
             "Qual produto Google é o mais adequado?",
        "options": ["A. Agent Search (ex-Vertex AI Search)",
                    "B. Conversational Agents",
                    "C. Vector Search",
                    "D. Speech-to-Text"],
        "answer": "B",
        "explain": ("Conversational Agents (Dialogflow) cria chatbots de "
                    "conversa sem código, com grounding nas fontes da empresa. "
                    "Agent Search é busca grounded; Vector Search é camada de "
                    "embeddings."),
    },
    {
        "q": "Uma operadora de telemarketing quer um copiloto que ajude o "
             "agente HUMANO em tempo real durante a ligação (sugerindo "
             "respostas e resumindo). Qual produto?",
        "options": ["A. NotebookLM",
                    "B. Agent Assist (ex-CCAI)",
                    "C. Gemini for Workspace",
                    "D. Model Garden"],
        "answer": "B",
        "explain": ("Agent Assist dá suporte em tempo real ao agente humano "
                    "durante conversas (sugestões, resumos, próximos passos)."),
    },
    {
        "q": "O time de dados precisa que o modelo responda perguntas sobre os "
             "PDFs internos de manuais técnicos, gerando citações. A "
             "estratégia + ferramenta mais alinhadas são:",
        "options": ["A. Fine-tuning do modelo nos PDFs",
                    "B. RAG/grounding na base de documentos (ex.: RAG Engine "
                    "ou Agent Search) com citações",
                    "C. Prompt com todos os PDFs na janela de contexto",
                    "D. Treinar um modelo com AutoML"],
        "answer": "B",
        "explain": ("RAG/grounding em documentos próprios é o padrão para "
                    "perguntas sobre corpus interno com citações — sem "
                    "re-treinar o modelo."),
    },
    {
        "q": "Qual sequência representa a hierarquia correta das 5 camadas do "
             "cenário GenAI do Google?",
        "options": ["A. Applications → Agents → Platforms → Models → "
                    "Infrastructure",
                    "B. Models → Applications → Infrastructure → Agents → "
                    "Platforms",
                    "C. Infrastructure → Models → Platforms → Agents → "
                    "Applications",
                    "D. Platforms → Infrastructure → Models → Applications → "
                    "Agents"],
        "answer": "A",
        "explain": ("O Google descreve o stack GenAI de cima para baixo: "
                    "Applications → Agents → Platforms → Models → "
                    "Infrastructure."),
    },
    {
        "q": "Uma equipe de P&D quer escolher o modelo Gemini certo para um "
             "assistente de código que exige raciocínio profundo. Qual é a "
             "escolha mais indicada?",
        "options": ["A. Gemini 1.5 Flash",
                    "B. Gemini 2.0 Flash",
                    "C. Gemini 2.5 Pro",
                    "D. Imagen 3"],
        "answer": "C",
        "explain": ("Gemini 2.5 Pro tem raciocínio profundo ('thinking'), "
                    "ideal para código/matemática/raciocínio complexo. Flash "
                    "prioriza velocidade/custo; Imagen é imagem."),
    },
    {
        "q": "Um cliente precisa escolher/testar modelos de terceiros e "
             "open-source (ex.: Gemma, Llama) antes de decidir. Onde ele "
             "faria isso no Google Cloud?",
        "options": ["A. Model Garden",
                    "B. NotebookLM",
                    "C. Conversational Agents",
                    "D. BigQuery"],
        "answer": "A",
        "explain": ("Model Garden é o hub de foundation models (Google + "
                    "parceiros + open-source) para descobrir, testar e "
                    "implantar."),
    },
    {
        "q": "Sobre a plataforma unificada de GenAI e agentes do Google Cloud "
             "(que o Next '26 renomeou de Vertex AI), qual afirmação é "
             "correta?",
        "options": ["A. Exige código obrigatório para usar",
                    "B. É a plataforma para construir e implantar agentes, "
                    "usar RAG Engine, Vector Search e AutoML",
                    "C. Só funciona com modelos da Google",
                    "D. Não suporta integração com dados empresariais"],
        "answer": "B",
        "explain": ("A plataforma (ex-Vertex AI, agora Gemini Enterprise Agent "
                    "Platform) integra agentes, RAG Engine, Vector Search, "
                    "AutoML e modelos de vários fornecedores — com dados "
                    "empresariais."),
    },
    {
        "q": "Qual produto gera vídeos a partir de texto/descrições?",
        "options": ["A. Imagen",
                    "B. Veo",
                    "C. Speech-to-Text",
                    "D. Translation AI"],
        "answer": "B",
        "explain": ("Veo = geração de VÍDEO; Imagen = imagem; Speech-to-Text "
                    "= áudio para texto; Translation = tradução."),
    },
    {
        "q": "Uma empresa quer IA de produtividade dentro do Gmail, Docs e "
             "Meet para os funcionários. Qual oferta?",
        "options": ["A. NotebookLM",
                    "B. Gemini for Workspace",
                    "C. Conversational Insights",
                    "D. Agent Platform AutoML"],
        "answer": "B",
        "explain": ("Gemini for Workspace traz IA (escrever, resumir, "
                    "transcrever) para Gmail, Docs, Sheets, Meet. NotebookLM é "
                    "para ancorar em seus documentos."),
    },
    {
        "q": "O time quer TREINAR um modelo de classificação customizado para "
             "o domínio da empresa SEM escrever código. Qual recurso?",
        "options": ["A. AutoML (na plataforma Agent Platform)",
                    "B. Model Garden",
                    "C. Agent Assist",
                    "D. NotebookLM"],
        "answer": "A",
        "explain": ("AutoML treina modelos customizados sem código, "
                    "aproveitando dados rotulados da empresa."),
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
        print("Aprovado! Na prova, preste atenção no nome exato do produto.")
    else:
        print("Decore a tabela 'job dos produtos' na seção 5 do quickref.md.")


if __name__ == "__main__":
    main()

# =========================== RESPOSTAS ===========================
# 1. B — Conversational Agents (chatbot sem código, grounded).
# 2. B — Agent Assist (copiloto do agente humano em tempo real).
# 3. B — RAG/grounding em documentos próprios com citações.
# 4. A — Applications → Agents → Platforms → Models → Infrastructure.
# 5. C — Gemini 2.5 Pro (raciocínio profundo, código).
# 6. A — Model Garden (hub de modelos).
# 7. B — Plataforma unificada (ex-Vertex AI): agentes, RAG Engine, Vector
#    Search, AutoML.
# 8. B — Veo (vídeo). Imagen é imagem.
# 9. B — Gemini for Workspace (Gmail, Docs, Meet).
# 10. A — AutoML (treinar sem código).

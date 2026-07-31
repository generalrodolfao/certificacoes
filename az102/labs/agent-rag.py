"""
AI-102 Lab: Agente RAG com Azure OpenAI + Azure AI Search

Fluxo:
  1. Recebe pergunta do usuário
  2. Gera embedding da pergunta (text-embedding-3-small)
  3. Busca chunks relevantes no Azure AI Search (vector + keyword)
  4. Monta prompt com contexto (grounding)
  5. Envia para o modelo GPT-4o
  6. Retorna resposta citando as fontes

Requisito: pip install openai azure-search-documents azure-identity
"""

import os
from openai import AzureOpenAI
from azure.core.credentials import AzureKeyCredential
from azure.search.documents import SearchClient


def gerar_embedding(texto: str, client: AzureOpenAI) -> list:
    """Gera embedding com text-embedding-3-small."""
    resp = client.embeddings.create(
        model=os.getenv("AZURE_EMBEDDING_DEPLOYMENT", "text-embedding-3-small"),
        input=texto,
    )
    return resp.data[0].embedding


def buscar_contexto(
    pergunta: str,
    search_client: SearchClient,
    openai_client: AzureOpenAI,
    top_k: int = 3,
) -> list:
    """
    Busca documentos relevantes usando busca híbrida (vector + keyword).
    Retorna lista de chunks extraídos.
    """
    # Gera embedding da pergunta
    embedding = gerar_embedding(pergunta, openai_client)

    # Busca híbrida: full-text + vector
    results = search_client.search(
        search_text=pergunta,             # busca keyword
        vector_queries=[{
            "vector": embedding,           # busca vetorial
            "k": top_k,
            "fields": "embedding",
            "kind": "vector",
        }],
        select=["id", "titulo", "conteudo", "fonte"],
        top=top_k,
        query_type="semantic",            # rerank semântico
        semantic_configuration_name="default",
    )

    contextos = []
    for doc in results:
        contextos.append({
            "id": doc["id"],
            "titulo": doc.get("titulo", ""),
            "conteudo": doc.get("conteudo", ""),
            "fonte": doc.get("fonte", ""),
            "score": doc["@search.score"],
        })
    return contextos


def montar_prompt(pergunta: str, contextos: list) -> list:
    """Monta mensagens do chat com contexto e instrução de grounding."""
    contexto_texto = "\n\n".join(
        f"[Fonte: {c['fonte'] or c['titulo']}]\n{c['conteudo']}"
        for c in contextos
    )

    system = (
        "Você é um assistente de IA especializado. Responda APENAS com base "
        "no contexto fornecido. Se o contexto não contiver a resposta, diga "
        "que não encontrou a informação. Sempre cite as fontes entre colchetes "
        "no formato [Fonte: nome]. Não invente informações."
    )

    mensagens = [
        {"role": "system", "content": system},
        {"role": "user", "content": f"Contexto:\n{contexto_texto}\n\n"
                                     f"Pergunta: {pergunta}\n\n"
                                     f"Responda com base apenas no contexto acima."},
    ]
    return mensagens


def perguntar(pergunta: str):
    """
    Pipeline RAG completo:
      pergunta → embedding → search → prompt → GPT → resposta
    """
    # Cliente OpenAI
    openai_client = AzureOpenAI(
        api_key=os.getenv("AZURE_OPENAI_KEY"),
        api_version=os.getenv("AZURE_OPENAI_VERSION", "2025-01-01-preview"),
        azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    )

    # Cliente Search
    search_client = SearchClient(
        endpoint=os.getenv("SEARCH_SERVICE_ENDPOINT"),
        index_name=os.getenv("SEARCH_INDEX_NAME", "rag-index"),
        credential=AzureKeyCredential(os.getenv("SEARCH_ADMIN_KEY")),
    )

    try:
        print(f"Pergunta: {pergunta}")
        print("1. Gerando embedding da pergunta...")
        print("2. Buscando documentos relevantes...")

        contextos = buscar_contexto(pergunta, search_client, openai_client)

        if not contextos:
            print("  Nenhum documento relevante encontrado.")
            print("3. Resposta: Não há informações suficientes.")

            # Fallback sem contexto
            resp = openai_client.chat.completions.create(
                model=os.getenv("AZURE_OPENAI_CHAT_DEPLOYMENT", "gpt-4o"),
                messages=[
                    {"role": "system", "content": "Você é um assistente útil."},
                    {"role": "user", "content": pergunta},
                ],
            )
            print(f"\nResposta (fallback): {resp.choices[0].message.content}")
            return

        print(f"  Encontrados {len(contextos)} documento(s).")
        for c in contextos:
            print(f"    [{c['fonte'] or c['titulo']}] score={c['score']:.4f}")

        print("3. Montando prompt com contexto (grounding)...")
        mensagens = montar_prompt(pergunta, contextos)

        print("4. Chamando GPT-4o...")
        resp = openai_client.chat.completions.create(
            model=os.getenv("AZURE_OPENAI_CHAT_DEPLOYMENT", "gpt-4o"),
            messages=mensagens,
            temperature=0.3,
            max_tokens=1024,
        )

        resposta = resp.choices[0].message.content
        print(f"\nResposta:\n{resposta}")

        return resposta

    except Exception as e:
        print(f"Erro no pipeline RAG: {e}")
        raise


if __name__ == "__main__":
    # Exemplo de pergunta
    pergunta = "Quais são os principais serviços de IA do Azure?"
    perguntar(pergunta)

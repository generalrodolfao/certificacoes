"""Lab 3 — Pipeline de RAG (Retrieval-Augmented Generation).

Estrutura conceitual de um sistema de RAG end-to-end. A prova NCA-GENL
testa a ORDEM e o PAPEL de cada etapa, nao o codigo em si.

Fixa os dominios Software Development (24%) e Experimentation (22%):
- chunking, embeddings, vector store, retrieval, geracao
- quando usar RAG vs fine-tuning vs prompt (RAG NAO altera pesos)
"""

# Placeholders para ilustrar o fluxo. Em producao:
#   - Embeding/modelo: Hugging Face transformers, NIM, NeMo Retriever
#   - Vector store: FAISS, Chroma, Milvus
#   - Orquestracao: LangChain/LangGraph
#   - Geracao: LLM servido por NIM/Triton

class VectorStore:
    """Vector store simplificado: guarda textos + embeddings e faz busca por
    similaridade (na pratica, por similaridade cosseno em vetores densos)."""

    def __init__(self) -> None:
        self._docs: list[dict] = []

    def add(self, text: str, embedding: list[float]) -> None:
        self._docs.append({"text": text, "embedding": embedding})

    def retrieve(self, query_embedding: list[float], top_k: int = 2) -> list[str]:
        # Na pratica: busca de vizinhos proximos (ANN) sobre os embeddings.
        # Aqui, didatico: retorna os primeiros documentos.
        return [d["text"] for d in self._docs[:top_k]]


def chunk_text(texto: str, chunk_size: int = 50) -> list[str]:
    """Divide o texto em chunks. Chunk bom = contexto suficiente sem ruido.
    Estrategias: fixed-size (com overlap) ou semantic chunking."""
    palavras = texto.split()
    return [" ".join(palavras[i:i + chunk_size]) for i in range(0, len(palavras), chunk_size)]


def embed(texto: str) -> list[float]:
    """Placeholder: retorna um vetor ficticio. Na pratica use um modelo de
    embeddings (ex.: sentence-transformers, NeMo Retriever)."""
    # Hash deterministico -> vetor de 4 dims (didatico, NAO e um embedding real).
    return [sum(ord(c) for c in texto[i::4]) for i in range(4)]


def build_index(store: VectorStore, documentos: list[str]) -> None:
    """ETAPA 1 - INDEXACAO: chunk -> embedding -> vector store."""
    print("[1/4] Indexacao:")
    for doc in documentos:
        for chunk in chunk_text(doc):
            store.add(chunk, embed(chunk))
            print(f"    + chunk ({len(chunk.split())} palavras) embutido no vector store")


def retrieve(store: VectorStore, pergunta: str) -> list[str]:
    """ETAPA 2 - RETRIEVAL: pergunta -> embedding -> busca por similaridade."""
    print("[2/4] Retrieval:")
    q_emb = embed(pergunta)
    trechos = store.retrieve(q_emb)
    for t in trechos:
        print(f"    * trecho recuperado: '{t[:50]}...'")
    return trechos


def generate(pergunta: str, contexto: str) -> str:
    """ETAPA 3 - GERACAO: contexto recuperado + pergunta -> prompt -> LLM.
    O LLM responde ANCORADO no contexto (grounding) -> menos alucinacao."""
    print("[3/4] Geracao:")
    prompt = f"""
Responda com base SOMENTE no contexto abaixo. Se nao souber, diga que nao sabe.

Contexto:
{contexto}

Pergunta: {pergunta}
Resposta:"""
    print("    prompt montado com contexto + pergunta (placeholders no lugar do LLM)")
    return "(resposta gerada pelo LLM - chame seu modelo aqui)"


def main() -> None:
    documentos = [
        "O plano premium da empresa inclui suporte 24h, armazenamento ilimitado "
        "e modelos generativos com acesso via API. A cobranca e mensal.",
        "O plano basico limita o numero de consultas diarias e nao inclui "
        "integracao com ferramentas externas.",
    ]

    store = VectorStore()
    build_index(store, documentos)

    pergunta = "Qual plano tem suporte 24h?"
    trechos = retrieve(store, pergunta)
    resposta = generate(pergunta, "\n".join(trechos))

    print("[4/4] Resposta:")
    print(f"    {resposta}")

    # ===== Fato que cai na prova =====
    print("\n" + "=" * 60)
    print("RAG NA PROVA (memorize):")
    print("  - Pipeline: Indexacao -> Retrieval -> Geracao (+ Avaliacao).")
    print("  - RAG NAO altera os pesos do modelo: injeta contexto na inferencia.")
    print("  - Usar RAG: dados proprietarios, conhecimento que muda com frequencia,")
    print("    reducao de alucinacao (grounding no documento).")
    print("  - Usar FINE-TUNING: mudar comportamento/estilo/dominio do modelo.")
    print("  - Chunking: fixo (com overlap) vs semantico. Grande = ruido; pequeno = perde contexto.")
    print("  - Ferramentas: LangChain (orquestracao), FAISS/Chroma (vector store),")
    print("    NeMo Retriever (recuperacao NVIDIA), NIM/Triton (servir o LLM).")
    print("  - Avaliacao: retrieval quality + faithfulness/groundedness.")
    print("=" * 60)


if __name__ == "__main__":
    main()

"""Lab 4 — Avaliacao de RAG e metricas de LLM.

Como medir a qualidade de um sistema RAG: recuperacao e resposta.
Didatico, sem chamadas a modelos (placeholders).

Fixa o dominio Experimentation (22%) da NCA-GENL:
- retrieval quality (recuperacao relevante)
- faithfulness / groundedness (resposta ancorada no contexto)
- perplexity, BLEU, ROUGE (direcao: qual e melhor?)
"""

from collections import Counter


def precision(top_k: list[str], relevantes: set[str]) -> float:
    """Precision@k: fracao dos itens recuperados que sao relevantes."""
    if not top_k:
        return 0.0
    return sum(1 for doc in top_k if doc in relevantes) / len(top_k)


def recall(top_k: list[str], relevantes: set[str]) -> float:
    """Recall@k: fracao dos itens relevantes que foram recuperados."""
    if not relevantes:
        return 0.0
    return sum(1 for doc in top_k if doc in relevantes) / len(relevantes)


def jaccard(a: str, b: str) -> float:
    """Jaccard: sobreposicao de palavras entre dois textos (simples)."""
    sa, sb = set(a.lower().split()), set(b.lower().split())
    inter = len(sa & sb)
    uniao = len(sa | sb)
    return inter / uniao if uniao else 0.0


def ngram_overlap(reference: str, candidate: str, n: int = 2) -> float:
    """Overlap de n-gramas (simulacao didatica de BLEU/ROUGE).
    BLEU = precisao de n-gramas | ROUGE = foco em recall (sobreposicao)."""
    ref = [reference.lower().split()[i:i + n] for i in range(len(reference.split()) - n + 1)]
    cand = [candidate.lower().split()[i:i + n] for i in range(len(candidate.split()) - n + 1)]
    if not ref or not cand:
        return 0.0
    count = sum(min(counter_ngram(ref)[tuple(g)], counter_ngram(cand)[tuple(g)])
                for g in set(map(tuple, ref)))
    return count / len(ref)


def counter_ngram(grams: list) -> Counter:
    return Counter(map(tuple, grams))


def faithfulness_score(resposta: str, contexto: str) -> float:
    """Faithfulness/groundedness: a resposta esta ANCORADA no contexto?
    Alta = poucos fatos inventados. Medida simples: sobreposicao de palavras."""
    score = jaccard(resposta, contexto)
    print(f"    Jaccard(resposta, contexto) = {score:.2f}")
    if score > 0.3:
        print("    -> resposta bem ancorada (grounded) - baixa chance de alucinacao")
    else:
        print("    -> resposta pouco ancorada - risco de alucinacao (mitigar com melhor retrieval/prompt)")
    return score


def main() -> None:
    # ===== 1) Retrieval quality =====
    print("=" * 60)
    print("1) QUALIDADE DA RECUPERACAO (retrieval quality)")
    documentos_relevantes = {"doc-1", "doc-3"}
    top_k = ["doc-1", "doc-2", "doc-3", "doc-4"]

    p = precision(top_k, documentos_relevantes)
    r = recall(top_k, documentos_relevantes)
    print(f"    Precision@k = {p:.2f} (dos recuperados, quantos eram relevantes?)")
    print(f"    Recall@k    = {r:.2f} (dos relevantes, quantos vieram na busca?)")

    # ===== 2) Faithfulness / groundedness =====
    print("\n2) FIDELIDADE DA RESPOSTA (faithfulness / groundedness)")
    contexto = "O plano premium custa R$ 99 por mes e inclui suporte 24h."
    resposta_ok = "O plano premium custa R$ 99 mensais com suporte 24h."
    resposta_ruim = "O plano premium e gratuito para sempre."

    print("  Contexto:", contexto)
    print("  Resposta boa:", resposta_ok)
    faithfulness_score(resposta_ok, contexto)
    print("  Resposta inventada:", resposta_ruim)
    faithfulness_score(resposta_ruim, contexto)

    # ===== 3) Metricas tradicionais (direcao!) =====
    print("\n3) METRICAS DE TEXTOS (memorize a direcao)")
    referencia = "o gato subiu no telhado da casa"
    candidata = "o gato subiu no telhado"
    print(f"  Referencia: '{referencia}'")
    print(f"  Candidata : '{candidata}'")
    print(f"    Overlap bigramas (simula BLEU/ROUGE) = {ngram_overlap(referencia, candidata):.2f}")

    print("\n" + "=" * 60)
    print("METRICAS NA PROVA (memorize):")
    print("  - Perplexity: quao bem o modelo preve o texto -> MENOR e melhor.")
    print("  - BLEU: precisao de n-gramas (traducao) -> maior e melhor.")
    print("  - ROUGE: sobreposicao de n-gramas (summarization, recall) -> maior.")
    print("  - BERTScore: similaridade semantica via embeddings -> maior.")
    print("  - Faithfulness/groundedness: resposta ancorada no contexto (RAG).")
    print("  - Relevance: resposta relevante a pergunta.")
    print("  - RAG eval = retrieval quality + faithfulness/groundedness.")
    print("  - LLM-as-judge e avaliacao humana: texto aberto, onde automaticas falham.")
    print("=" * 60)


if __name__ == "__main__":
    main()

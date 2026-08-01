"""Lab 1 — Self-Attention (Q/K/V) com NumPy.

Demonstra o mecanismo central do transformer: cada token calcula a
relevancia dos demais tokens da sequencia via Query/Key/Value.

Fixa o dominio Core ML/AI (30%) da NCA-GENL:
- self-attention, multi-head attention, positional encoding
- por que attention e paralelizavel em GPU (matmul)
"""

import numpy as np


def softmax(x: np.ndarray) -> np.ndarray:
    """Softmax estavel ao longo do ultimo eixo (normaliza para probabilidades)."""
    x = x - np.max(x, axis=-1, keepdims=True)
    return np.exp(x) / np.sum(np.exp(x), axis=-1, keepdims=True)


def scaled_dot_product_attention(Q: np.ndarray, K: np.ndarray, V: np.ndarray) -> np.ndarray:
    """Attention(Q, K, V) = softmax(Q.K^T / sqrt(d_k)).V

    - Q.K^T: similaridade entre a query de cada token e as keys dos demais
    - / sqrt(d_k): escala para evitar valores grandes que saturam o softmax
    - softmax: pesos de atencao (probabilidades, somam 1 por token)
    - .V: combinacao ponderada dos valores
    """
    d_k = K.shape[-1]
    scores = Q @ K.T / np.sqrt(d_k)   # matmul -> paralelizavel em GPU
    weights = softmax(scores)
    return weights @ V, weights


def main() -> None:
    # 3 tokens, cada um com embedding de dimensao 4 (simulacao).
    # Na pratica: tokenizacao (BPE/WordPiece) -> embeddings -> Q/K/V (linear).
    print("Embeddings de entrada (3 tokens x 4 dims):")
    X = np.array(
        [
            [1.0, 0.0, 0.5, 0.2],  # token "gato"
            [0.0, 1.0, 0.3, 0.8],  # token "persegue"
            [0.5, 0.4, 1.0, 0.1],  # token "rato"
        ]
    )
    print(X)

    # Na pratica Q, K, V sao projecoes lineares aprendidas dos embeddings.
    # Aqui usamos o proprio embedding como Q=K=V (simplificacao didatica).
    Q = K = V = X

    print("\nCalculando scaled dot-product attention...")
    output, weights = scaled_dot_product_attention(Q, K, V)

    print("\nMatriz de atencao (pesos) - linha i: como o token i distribui atencao:")
    print(np.round(weights, 3))
    print("  -> 'gato' e 'rato' tem alta atencao mutua (relacao sintatica/semantica).")

    print("\nSaida da attention (cada token agora carrega contexto dos demais):")
    print(np.round(output, 3))

    # ===== Fato que cai na prova =====
    print("\n" + "=" * 60)
    print("POR QUE GPU ACELERA TRANSFORMERS:")
    print("  - Attention e Q.K^T, softmax, .V = operacoes de matmul em massa.")
    print("  - Matmul e paralelizavel: GPU tem milhares de cores/Tensor Cores.")
    print("  - Em uma CPU (poucos cores) a sequencia de matmuls roda em serie;")
    print("    em GPU os matmuls gigantes rodam divididos em paralelo.")
    print("  - Isso explica por que treino e inferencia de LLM dependem de GPU.")
    print("  - Multi-head attention = varias atencoes em paralelo -> mais relacoes.")
    print("  - Positional encoding injeta a ordem (attention nao tem ordem natural).")
    print("=" * 60)


if __name__ == "__main__":
    main()

"""Lab 5 — GPU vs CPU: por que GPU acelera LLM.

Compara o custo de um matmul em CPU (serial) vs GPU (paralelo) e mostra
a tabela ASCII que resume a diferenca. Educacional, roda em CPU.

Fixa o dominio Core ML/AI (30%) + fundamentos da stack NVIDIA:
- LLM = matmul (Q.K^T, pesos, feed-forward) em escala massiva
- GPU = paralelismo massivo (milhares de cores / Tensor Cores)
"""

import time

import numpy as np


def matmul_cpu_serial(A: np.ndarray, B: np.ndarray) -> np.ndarray:
    """Matmul "na mao" em laco serial: simula o comportamento de poucos cores.
    Para fins didaticos (lento de proposito)."""
    n = A.shape[0]
    C = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            for k in range(n):
                C[i, j] += A[i, k] * B[k, j]
    return C


def main() -> None:
    n = 8  # pequeno para o laco serial terminar rapido

    print("=" * 60)
    print("GPU vs CPU - por que LLMs precisam de GPU")
    print("=" * 60)
    print(f"\nMultiplicando matrizes {n}x{n} (simula um bloco de attention/matmul)...")

    rng = np.random.default_rng(42)
    A = rng.random((n, n))
    B = rng.random((n, n))

    # CPU: laco serial (poucos cores executando operacoes em sequencia)
    t0 = time.perf_counter()
    C_serial = matmul_cpu_serial(A, B)
    t_cpu = time.perf_counter() - t0

    # CPU otimizada (numpy usa threads/BLAS) e a mesma operacao em "paralelo"
    t1 = time.perf_counter()
    C_vec = A @ B
    t_vec = time.perf_counter() - t1

    assert np.allclose(C_serial, C_vec, atol=1e-8), "resultados devem bater"

    print(f"  laco serial (3 loops) : {t_cpu * 1e3:9.3f} ms")
    print(f"  vetorizado (BLAS)     : {t_vec * 1e3:9.3f} ms  (~{t_cpu / t_vec:.0f}x mais rapido)")
    print(f"  resultado identico: {np.allclose(C_serial, C_vec, atol=1e-8)}")

    print("\n" + "=" * 60)
    print("TABELA QUE CAI NA PROVA (resumo conceitual):")
    print("=" * 60)
    tabela = """
+---------------------+----------------------------------+------------------------------------+
|                     | CPU (Core)                       | GPU (ex.: A100/H100)               |
+---------------------+----------------------------------+------------------------------------+
| Cores               | ~8-32 cores 'poderosos'          | Milhares de cores / Tensor Cores   |
| Filosofia           | Poucos cores, alta frequencia    | Muitos cores, alta paralelizacao   |
| Melhor para         | Sequencial, latencia baixa       | Matmul/attention em massa (LLM)    |
| Execucao de matmul  | Serie (loop por elemento)        | Paralela (matriz dividida)         |
| Aplicacoes de IA    | Pre-processamento, servico       | Treino e inferencia de LLM         |
+---------------------+----------------------------------+------------------------------------+
"""
    print(tabela)

    print("=" * 60)
    print("POR QUE A GPU VENCE EM LLMs:")
    print("  - Attention(Q,K,V) = softmax(Q.K^T/sqrt(d)).V -> matmul gigantes.")
    print("  - Feed-forward e embeddings tambem sao matmul.")
    print("  - Matmul e a operacao mais paralelizavel: milhares de produtos")
    print("    independentes podem rodar ao mesmo tempo nos cores da GPU.")
    print("  - Tensor Cores (GPU) fazem matmul 4x4 especializado ainda mais rapido.")
    print("  - Sem GPU, treinar/inferir um LLM grande seria inviavel em tempo util.")
    print("  - Stack: CUDA (programacao) -> cuBLAS/cuDNN (primitivas) ->")
    print("    frameworks (PyTorch/HF) -> servico (Triton/NIM/TensorRT-LLM).")
    print("=" * 60)


if __name__ == "__main__":
    main()

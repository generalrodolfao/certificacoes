"""Lab Responsible AI — checklist de IA responsavel (sem boto3).

Revisa o dominio 4 da AIF-C01: bias, fairness, robustez, veracidade,
transparencia e as ferramentas AWS correspondentes (Clarify, A2I,
Model Monitor, Model Cards, Guardrails).
"""

# Caracteristicas da IA responsavel (memorize).
CARACTERISTICAS = [
    ("Bias", "Vies sistematico nos dados/modelo que prejudica grupos"),
    ("Fairness", "Tratamento justo entre grupos demograficos"),
    ("Inclusivity", "Sistemas acessiveis e representativos"),
    ("Robustez", "Funciona bem com variacoes e ataques"),
    ("Safety", "Sem saidas prejudiciais ou perigosas"),
    ("Veracidade", "Saidas verdadeiras (mitigar alucinacao)"),
]

# Problema -> ferramenta AWS (pergunta classica da prova).
FERRAMENTAS = [
    ("Detectar/medir vies em dados e modelos", "Amazon SageMaker Clarify"),
    ("Explicar predicoes (explicabilidade)", "Amazon SageMaker Clarify"),
    ("Revisao humana de predicoes de baixa confianca", "Amazon Augmented AI (A2I)"),
    ("Monitorar drift em producao", "Amazon SageMaker Model Monitor"),
    ("Documentar modelo (limite, metricas, decisoes)", "Amazon SageMaker Model Cards"),
    ("Filtrar conteudo toxico/PII em prompts e respostas", "Amazon Bedrock Guardrails"),
    ("Avaliar vies/toxicidade/alucinacao dos FMs", "Amazon Bedrock Model Evaluation"),
]

# Riscos legais de GenAI (memorize).
RISCOS = [
    "Infringencia de propriedade intelectual",
    "Saidas enviesadas que prejudicam grupos",
    "Perda de confianca do cliente",
    "Risco ao usuario final",
    "Alucinacao (informacao falsa plausivel)",
]


def main() -> None:
    print("=" * 72)
    print("IA RESPONSAVEL — revisao AIF-C01 (dominio 4)".center(72))
    print("=" * 72)

    print("\n[Caracteristicas]")
    for nome, desc in CARACTERISTICAS:
        print(f"  - {nome:<12} {desc}")

    print("\n[Problema -> Ferramenta]")
    for prob, fer in FERRAMENTAS:
        print(f"  - {prob:<52} -> {fer}")

    print("\n[Riscos legais da GenAI]")
    for risco in RISCOS:
        print(f"  - {risco}")

    print("\n[Dicas de prova]")
    print("  'Medir vies'          -> SageMaker Clarify (nao confunda com Model Monitor).")
    print("  'Filtrar conteudo'     -> Bedrock Guardrails.")
    print("  'Humano no loop'       -> Amazon A2I.")
    print("  Dados devem ser: inclusivos, diversos, curados e balanceados.")
    print("  Prefira modelos explicaveis quando a decisao afeta pessoas.")


if __name__ == "__main__":
    main()

"""Lab RAG Concepts — revisao educacional do RAG (sem boto3).

Explica o pipeline de Retrieval Augmented Generation, conceito central
do dominio 3 da AIF-C01: embeddings, vector database, recuperacao e
grounding. O modelo NAO e retreinado — o contexto e injetado na consulta.
"""

# Pipeline RAG em 4 etapas (offline + online).
PIPELINE = [
    ("1. Ingestao", "Documentos sao lidos e divididos em pedacos (chunking)."),
    ("2. Embeddings", "Cada pedaco vira um vetor numerico de significado (embedding)."),
    ("3. Vector DB", "Vetores sao armazenados em um banco de similaridade."),
    ("4. Consulta", "Pergunta vira embedding e busca os trechos mais similares."),
    ("5. Grounding", "Trechos + pergunta formam o prompt enviado ao FM."),
]

# O que muda em cada tecnica (pergunta classica da prova).
TECNICAS = [
    ("Prompt engineering", "Nada muda no modelo", "Baixo", "1a tentativa sempre"),
    ("RAG", "Nada — contexto na consulta", "Medio", "Dados que mudam, citacao, privacidade"),
    ("Fine-tuning", "Pesos ajustados", "Alto", "Especializar tom/formato/dominio"),
]

VECTOR_DBS = [
    "Amazon OpenSearch Service",
    "Amazon Aurora",
    "Amazon Neptune",
    "Amazon RDS for PostgreSQL",
]


def main() -> None:
    print("=" * 72)
    print("RETRIEVAL AUGMENTED GENERATION (RAG) — revisao AIF-C01".center(72))
    print("=" * 72)

    print("\n[Pipeline]")
    for titulo, desc in PIPELINE:
        print(f"  {titulo}: {desc}")

    print("\n[Quando usar RAG]")
    print("  - Conhecimento proprietario/privado que precisa de fonte (citacao)")
    print("  - Dados que mudam com frequencia (nao vale retreinar)")
    print("  - Reduzir alucinacao: resposta 'grounded' nos documentos")
    print("  - Sem custo de retreino — custo = busca + tokens de contexto")

    print("\n[RAG vs fine-tuning vs prompt]")
    for nome, muda, custo, uso in TECNICAS:
        print(f"  {nome:<20} muda: {muda:<32} custo: {custo:<7} quando: {uso}")

    print("\n[Vector DBs citados na prova]")
    for db in VECTOR_DBS:
        print(f"  - {db}")

    print("\n[Dica de prova]")
    print("  'Responder com base nos documentos da empresa SEM retreinar' -> RAG + Knowledge Bases.")
    print("  'Adaptar o tom/formato com dados rotulados' -> fine-tuning.")


if __name__ == "__main__":
    main()

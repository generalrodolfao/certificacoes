"""
AI-102 Lab: Azure AI Search - Criar índice, indexar documentos e pesquisar
Requisito: pip install azure-search-documents azure-identity
"""

import os
import json
from azure.core.credentials import AzureKeyCredential
from azure.search.documents import SearchClient
from azure.search.documents.indexes import SearchIndexClient
from azure.search.documents.indexes.models import (
    SearchIndex,
    SearchField,
    SearchFieldDataType,
    SimpleField,
    SearchableField,
    VectorSearch,
    VectorSearchProfile,
    HnswAlgorithmConfiguration,
)


def run_search_lab():
    """
    Demonstra:
      1. Criação de índice com campos textuais e vetores
      2. Upload de documentos
      3. Pesquisa全文 (keyword) e vetorial (vector)
    """
    service_endpoint = os.getenv("SEARCH_SERVICE_ENDPOINT")
    admin_key = os.getenv("SEARCH_ADMIN_KEY")

    if not service_endpoint or not admin_key:
        raise ValueError("Defina SEARCH_SERVICE_ENDPOINT e SEARCH_ADMIN_KEY.")

    index_name = "ai102-livros"

    # ------------------------------------------------------------------ #
    # 1. DEFINIÇÃO DO ÍNDICE                                              #
    # ------------------------------------------------------------------ #
    fields = [
        SimpleField(name="id", type=SearchFieldDataType.String, key=True),
        SearchableField(
            name="titulo",
            type=SearchFieldDataType.String,
            analyzer_name="pt-BR.lucene",
        ),
        SearchableField(
            name="descricao",
            type=SearchFieldDataType.String,
            analyzer_name="pt-BR.lucene",
        ),
        SearchField(
            name="autores",
            type=SearchFieldDataType.Collection(SearchFieldDataType.String),
            filterable=True,
            facetable=True,
        ),
        SimpleField(
            name="ano_publicacao",
            type=SearchFieldDataType.Int32,
            filterable=True,
            sortable=True,
        ),
        SimpleField(
            name="categoria",
            type=SearchFieldDataType.String,
            filterable=True,
            facetable=True,
        ),
        # Campo vetorial para embeddings (dimensão 1536 = text-embedding-3-small)
        SearchField(
            name="embedding",
            type=SearchFieldDataType.Collection(SearchFieldDataType.Single),
            searchable=True,
            vector_search_dimensions=1536,
            vector_search_profile_name="profile-hnsw",
        ),
    ]

    # Configuração de busca vetorial
    vector_search = VectorSearch(
        algorithms=[
            HnswAlgorithmConfiguration(name="hnsw-config"),
        ],
        profiles=[
            VectorSearchProfile(
                name="profile-hnsw",
                algorithm_configuration_name="hnsw-config",
            ),
        ],
    )

    index = SearchIndex(
        name=index_name,
        fields=fields,
        vector_search=vector_search,
    )

    # Cria o cliente de índice
    index_client = SearchIndexClient(
        endpoint=service_endpoint,
        credential=AzureKeyCredential(admin_key),
    )

    print(f"Criando índice '{index_name}'...")
    try:
        index_client.create_or_update_index(index)
        print("  Índice criado/atualizado.")
    except Exception as e:
        print(f"  Erro ao criar índice: {e}")
        raise

    # ------------------------------------------------------------------ #
    # 2. UPLOAD DE DOCUMENTOS                                             #
    # ------------------------------------------------------------------ #
    documentos = [
        {
            "id": "1",
            "titulo": "Inteligência Artificial no Azure",
            "descricao": "Guia completo sobre serviços de IA do Azure incluindo "
                         "Azure OpenAI, AI Vision, Language e Search.",
            "autores": ["Maria Silva", "João Pereira"],
            "ano_publicacao": 2024,
            "categoria": "Tecnologia",
            "embedding": [0.0] * 1536,  # placeholder (ideal: gerar embeddings reais)
        },
        {
            "id": "2",
            "titulo": "Machine Learning Engineering",
            "descricao": "Práticas de MLops, deployment de modelos e pipelines "
                         "de inferência em produção.",
            "autores": ["Carlos Souza"],
            "ano_publicacao": 2023,
            "categoria": "Dados",
            "embedding": [0.0] * 1536,
        },
        {
            "id": "3",
            "titulo": "Processamento de Linguagem Natural com Python",
            "descricao": "Análise de sentimentos, NER, sumarização e chatbots "
                         "usando NLTK, spaCy e transformers.",
            "autores": ["Ana Oliveira", "Pedro Costa", "Lucas Mendes"],
            "ano_publicacao": 2024,
            "categoria": "IA",
            "embedding": [0.0] * 1536,
        },
    ]

    search_client = SearchClient(
        endpoint=service_endpoint,
        index_name=index_name,
        credential=AzureKeyCredential(admin_key),
    )

    print("\nFazendo upload de documentos...")
    try:
        result = search_client.upload_documents(documents=documentos)
        for r in result:
            print(f"  Documento {r.key}: {'sucesso' if r.succeeded else 'falha'}")
    except Exception as e:
        print(f"  Erro no upload: {e}")
        raise

    # ------------------------------------------------------------------ #
    # 3. PESQUISA KEYWORD (FULL-TEXT)                                     #
    # ------------------------------------------------------------------ #
    print("\n" + "=" * 60)
    print("PESQUISA FULL-TEXT: 'linguagem natural'")
    print("=" * 60)

    results = search_client.search(
        search_text="linguagem natural",
        select=["titulo", "descricao", "autores"],
        top=3,
    )

    for doc in results:
        score = doc["@search.score"]
        print(f"\n  Score: {score:.4f}")
        print(f"  Título: {doc['titulo']}")
        print(f"  Autores: {', '.join(doc['autores'])}")

    # ------------------------------------------------------------------ #
    # 4. PESQUISA COM FILTRO                                              #
    # ------------------------------------------------------------------ #
    print("\n" + "=" * 60)
    print("PESQUISA FILTRADA: categoria='IA'")
    print("=" * 60)

    results = search_client.search(
        search_text="*",
        filter="categoria eq 'IA'",
        select=["titulo", "ano_publicacao"],
    )

    for doc in results:
        print(f"  - {doc['titulo']} ({doc['ano_publicacao']})")

    # ------------------------------------------------------------------ #
    # 5. LIMPEZA (opcional)                                               #
    # ------------------------------------------------------------------ #
    # Descomente abaixo para deletar o índice ao final:
    # print("\nDeletando índice...")
    # index_client.delete_index(index_name)
    # print("  Índice deletado.")


if __name__ == "__main__":
    run_search_lab()

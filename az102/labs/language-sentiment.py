"""
AI-102 Lab: Análise de Texto com Azure AI Language
Requisito: pip install azure-ai-textanalytics azure-identity
"""

import os
from azure.core.credentials import AzureKeyCredential
from azure.ai.textanalytics import TextAnalyticsClient


def analyze_text(documentos: list):
    """
    Executa análise de sentimento, extração de entidades e detecção de PII.
    """
    endpoint = os.getenv("LANGUAGE_ENDPOINT")
    key = os.getenv("LANGUAGE_KEY")

    if not endpoint or not key:
        raise ValueError("Defina LANGUAGE_ENDPOINT e LANGUAGE_KEY no ambiente.")

    client = TextAnalyticsClient(
        endpoint=endpoint,
        credential=AzureKeyCredential(key),
    )

    try:
        # --- Sentiment Analysis ---
        print("=" * 60)
        print("ANÁLISE DE SENTIMENTO")
        print("=" * 60)

        sentiment_result = client.analyze_sentiment(documents=documentos)
        for i, doc in enumerate(sentiment_result):
            if doc.is_error:
                print(f"  Erro no documento {i}: {doc.error}")
                continue
            print(f"  Documento {i+1}: sentimento={doc.sentiment}")
            print(f"    Positivo: {doc.confidence_scores.positive:.2%}")
            print(f"    Neutro:   {doc.confidence_scores.neutral:.2%}")
            print(f"    Negativo: {doc.confidence_scores.negative:.2%}")
            for frase in doc.sentences:
                print(f"    \"{frase.text[:60]}...\" → {frase.sentiment}")

        # --- Entity Recognition (NER) ---
        print("\n" + "=" * 60)
        print("RECONHECIMENTO DE ENTIDADES (NER)")
        print("=" * 60)

        entities_result = client.recognize_entities(documents=documentos)
        for i, doc in enumerate(entities_result):
            if doc.is_error:
                print(f"  Erro no documento {i}: {doc.error}")
                continue
            print(f"  Documento {i+1}:")
            for ent in doc.entities:
                print(f"    - {ent.text} ({ent.category}) confiança: {ent.confidence_score:.2%}")

        # --- PII Detection ---
        print("\n" + "=" * 60)
        print("DETECÇÃO DE PII (Informações Pessoais)")
        print("=" * 60)

        pii_result = client.recognize_pii_entities(documents=documentos)
        for i, doc in enumerate(pii_result):
            if doc.is_error:
                print(f"  Erro no documento {i}: {doc.error}")
                continue
            print(f"  Documento {i+1}: redacted=\"{doc.redacted_text[:80]}...\"")
            for ent in doc.entities:
                print(f"    - {ent.text} → [{ent.category}] confiança: {ent.confidence_score:.2%}")

    except Exception as e:
        print(f"Erro na análise de texto: {e}")
        raise


if __name__ == "__main__":
    docs = [
        "Olá! Meu nome é João Silva, meu CPF é 123.456.789-00 e meu email "
        "é joao@email.com. Estou muito satisfeito com o atendimento recebido "
        "na agência da Av. Paulista, 1000, São Paulo - SP.",

        "Infelizmente o produto veio com defeito e não consigo falar com "
        "o suporte. Minha paciência está se esgotando. Aguardo retorno "
        "urgente para o telefone (11) 98765-4321.",
    ]
    analyze_text(docs)

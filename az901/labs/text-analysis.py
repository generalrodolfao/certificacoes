"""
Análise de texto com Azure AI Language (Foundry Tools).
Necessário: pip install azure-ai-textanalytics python-dotenv
"""

import os
from dotenv import load_dotenv
from azure.ai.textanalytics import TextAnalyticsClient
from azure.core.credentials import AzureKeyCredential

load_dotenv()

# Configuração - obtenha endpoint e key do recurso Language no Foundry
endpoint = os.getenv("LANGUAGE_ENDPOINT", "https://my-language-resource.cognitiveservices.azure.com")
key = os.getenv("LANGUAGE_KEY", "my-language-key")

client = TextAnalyticsClient(endpoint=endpoint, credential=AzureKeyCredential(key))

documentos = [
    "Estou muito feliz com o curso de IA da Microsoft! Meu telefone é 11 99999-0000 "
    "e meu email joao@example.com. Trabalho na Microsoft desde 2020."
]

# 1. Análise de sentimento
sentimento = client.analyze_sentiment(documentos)[0]
print(f"Sentimento geral: {sentimento.sentiment}")
print(f"Confiança - positivo: {sentimento.confidence_scores.positive:.2f}, "
      f"neutro: {sentimento.confidence_scores.neutral:.2f}, "
      f"negativo: {sentimento.confidence_scores.negative:.2f}")

# 2. Extração de entidades
entidades = client.recognize_entities(documentos)[0]
print("\nEntidades reconhecidas:")
for entidade in entidades.entities:
    print(f"  - {entidade.text} ({entidade.category})")

# 3. Detecção de informações pessoais (PII)
pii = client.recognize_pii_entities(documentos)[0]
print("\nDados pessoais detectados:")
for item in pii.entities:
    print(f"  - {item.text} (categoria: {item.category}, confiança: {item.confidence_score:.2f})")

print(f"\nTexto redigido:\n{pii.redacted_text}")

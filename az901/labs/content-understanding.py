"""
Extração de campos de documentos com Azure AI Content Understanding.
Necessário: pip install azure-ai-contentunderstanding python-dotenv
"""

import os
from dotenv import load_dotenv
from azure.ai.contentunderstanding import ContentUnderstandingClient
from azure.identity import DefaultAzureCredential

load_dotenv()

# O Content Understanding faz parte do ecossistema Foundry.
# O recurso é criado via portal Azure (AI Content Understanding) ou via Foundry.
endpoint = os.getenv("CONTENT_UNDERSTANDING_ENDPOINT",
                     "https://my-cu-resource.cognitiveservices.azure.com")

client = ContentUnderstandingClient(
    endpoint=endpoint,
    credential=DefaultAzureCredential()
)

# 1. Cria um analisador com esquema de campos desejados
analisador = client.create_or_update_analyzer(
    analyzer_id="extrator-nota-fiscal",
    body={
        "description": "Extrai dados de notas fiscais",
        "schema": {
            "fields": {
                "numero_nf": {"type": "string"},
                "data_emissao": {"type": "date"},
                "valor_total": {"type": "number"},
                "cnpj_emitente": {"type": "string"},
                "nome_cliente": {"type": "string"},
            }
        }
    }
)
print(f"Analisador '{analisador.id}' criado/atualizado.")

# 2. Envia um documento para análise (PDF, imagem ou URL)
operacao = client.begin_analyze(
    analyzer_id=analisador.id,
    body={
        "document": {
            "type": "document_url",
            "url": "https://example.com/minha-nota-fiscal.pdf"
        }
    }
)
resultado = operacao.result()
print(f"Análise concluída. Status: {resultado.status}")

# 3. Extrai os campos reconhecidos
if resultado.result and resultado.result.get("fields"):
    campos = resultado.result["fields"]
    print("\nCampos extraídos:")
    for nome, valor in campos.items():
        print(f"  {nome}: {valor.get('value', 'N/A')} (confiança: {valor.get('confidence', 'N/A')})")
else:
    print("Nenhum campo extraído. Verifique o documento e o esquema.")

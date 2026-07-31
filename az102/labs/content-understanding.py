"""
AI-102 Lab: Content Understanding - Extração de informações de documentos
Requisito: pip install requests python-dotenv
  - SDK preview: pip install azure-ai-contentunderstanding
  - Alternativa via REST API demonstrada abaixo.
"""

import os
import json
import requests


def extract_with_content_understanding(document_url: str, endpoint: str, key: str):
    """
    Usa a API REST do Content Understanding para extrair campos de um documento.

    Fluxo:
      1. Criar um analisador (analyzer) com schema dos campos desejados
      2. Analisar o documento
      3. Obter o resultado com os campos extraídos
    """
    headers = {
        "Ocp-Apim-Subscription-Key": key,
        "Content-Type": "application/json",
    }

    # ------------------------------------------------------------------ #
    # 1. Cria (ou atualiza) o analisador com o schema de extração        #
    #    Schema define os campos a extrair + tipo + descrição (few-shot  #
    #    opcional com exemplos).                                         #
    # ------------------------------------------------------------------ #
    analyzer_id = "extrator-contrato"  # nome do analyzer
    analyzer_url = f"{endpoint}/contentunderstanding/analyzers/{analyzer_id}?api-version=2024-12-01-preview"

    analyzer_body = {
        "properties": {
            "description": "Extrator de dados de contrato de prestação de serviços",
            "scenario": "document",
            "fieldSchema": {
                "fields": {
                    "partes": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "Nomes das partes envolvidas no contrato",
                    },
                    "data_assinatura": {
                        "type": "string",
                        "description": "Data de assinatura do contrato",
                    },
                    "valor_total": {
                        "type": "number",
                        "description": "Valor total do contrato",
                    },
                    "objeto": {
                        "type": "string",
                        "description": "Descrição do objeto do contrato",
                    },
                    "clausulas_principais": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "Principais cláusulas do contrato",
                    },
                }
            },
        }
    }

    print("Criando/atualizando analyzer...")
    # PUT = cria ou atualiza
    resp = requests.put(analyzer_url, headers=headers, json=analyzer_body)
    if resp.status_code not in (200, 201):
        print(f"Falha ao criar analyzer: {resp.status_code} - {resp.text}")
        return
    print("  Analyzer pronto.")

    # ------------------------------------------------------------------ #
    # 2. Envia o documento para análise                                   #
    # ------------------------------------------------------------------ #
    analyze_url = f"{endpoint}/contentunderstanding/analyzers/{analyzer_id}:analyze?api-version=2024-12-01-preview"

    analyze_body = {
        "url": document_url,
    }

    print("Enviando documento para análise...")
    resp = requests.post(analyze_url, headers=headers, json=analyze_body)
    if resp.status_code != 202:
        print(f"Falha ao enviar documento: {resp.status_code} - {resp.text}")
        return

    # Obtém a URL de status (Operation-Location) para polling
    operation_location = resp.headers.get("Operation-Location")
    if not operation_location:
        print("Header Operation-Location não encontrado.")
        return

    print(f"  Documento enviado. Polling em: {operation_location}")

    # ------------------------------------------------------------------ #
    # 3. Polling até o resultado estar disponível                        #
    # ------------------------------------------------------------------ #
    import time

    result = None
    for attempt in range(30):  # timeout ~5 min
        time.sleep(10)
        resp = requests.get(operation_location, headers=headers)
        if resp.status_code != 200:
            continue

        status_data = resp.json()
        status = status_data.get("status")
        print(f"  Status [{attempt*10}s]: {status}")

        if status == "succeeded":
            result = status_data.get("result", {})
            break
        elif status == "failed":
            print(f"Falha na análise: {status_data.get('error', {}).get('message', '')}")
            return

    if not result:
        print("Timeout: análise não concluiu dentro do tempo esperado.")
        return

    # ------------------------------------------------------------------ #
    # 4. Exibe os campos extraídos                                       #
    # ------------------------------------------------------------------ #
    print("\n" + "=" * 60)
    print("CAMPOS EXTRAÍDOS")
    print("=" * 60)

    # O resultado contém fields + content (texto bruto)
    fields = result.get("fields", {})
    for nome, valor in fields.items():
        print(f"  {nome}: {valor.get('valueString', json.dumps(valor))}")

    # Exibe trechos do conteúdo extraído
    content = result.get("content", "")
    if content:
        print(f"\n--- Trecho do conteúdo ({len(content)} chars) ---")
        print(content[:500] + ("..." if len(content) > 500 else ""))

    return result


if __name__ == "__main__":
    endpoint = os.getenv("CONTENT_UNDERSTANDING_ENDPOINT")
    key = os.getenv("CONTENT_UNDERSTANDING_KEY")

    if not endpoint or not key:
        raise ValueError(
            "Defina CONTENT_UNDERSTANDING_ENDPOINT e CONTENT_UNDERSTANDING_KEY."
        )

    # URL pública de um contrato de exemplo (PDF)
    doc_url = "https://raw.githubusercontent.com/Azure-Samples/azure-ai-docs-samples/main/samples/ContentUnderstanding/contract.pdf"
    extract_with_content_understanding(doc_url, endpoint, key)

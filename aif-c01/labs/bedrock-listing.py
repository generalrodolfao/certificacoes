"""Lab Bedrock Listing — listar foundation models disponíveis.

Usa boto3 para consultar os foundation models que sua conta tem acesso
via Amazon Bedrock. Somente leitura (sem custo). Conceito AIF-C01:
identificar o catalogo de FMs e os parametros de selecao de modelo
(custo, modalidade, latencia, janela de contexto).
"""

import boto3

REGION = "us-east-1"  # Ajuste conforme sua regiao (ex.: sa-east-1)


def main() -> None:
    try:
        # Cliente do plano de controle do Bedrock (lista o catalogo de FMs).
        bedrock = boto3.client("bedrock", region_name=REGION)
        response = bedrock.list_foundation_models()

        models = response.get("modelSummaries", [])
        print(f"[OK] {len(models)} foundation model(s) acessiveis na regiao {REGION}.\n")

        # Ordena por provedor e imprime as colunas que a prova cobra.
        for m in sorted(models, key=lambda x: x.get("providerName", "")):
            provider = m.get("providerName", "-")
            model_id = m.get("modelId", "-")
            modalities = m.get("inputModalities", [])
            streaming = m.get("inferenceTypesSupported", [])
            print(f"- {provider:<16} {model_id}")
            print(f"    modalidades: {', '.join(modalities)} | "
                  f"inferencia: {', '.join(streaming)}")

    except Exception as e:
        print(f"[ERRO] Nao foi possivel listar os FMs: {e}")
        print("       Verifique suas credenciais, a regiao e as permissoes IAM.")


if __name__ == "__main__":
    main()

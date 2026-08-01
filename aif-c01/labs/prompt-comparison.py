"""Lab Prompt Comparison — zero-shot vs few-shot no Amazon Bedrock.

Compara tecnicas de prompt engineering chamando a API do Bedrock
(boto3 bedrock-runtime). Os valores de MODEL_ID e texto sao PLACEHOLDERS:
edite com um modelo e dados reais da sua conta antes de rodar.

Conceito AIF-C01: zero-shot (sem exemplos) vs few-shot (com exemplos),
temperatura baixa = resposta mais deterministica.
"""

import boto3

REGION = "us-east-1"
# PLACEHOLDER: troque por um modelId acessivel na sua conta
# (rode labs/bedrock-listing.py para listar). Ex.: "amazon.nova-micro-v1:0"
MODEL_ID = "SEU_MODEL_ID_AQUI"

# PLACEHOLDER: texto de exemplo do dominio da aplicacao.
TEXTO_ANALISAR = (
    "O pagamento do pedido 4821 foi debitado duas vezes na minha fatura "
    "e eu nao consigo reembolso apos 5 contatos com o suporte."
)

ZERO_SHOT = f"""Classifique o sentimento do texto como POSITIVO, NEUTRO ou NEGATIVO.
Responda apenas com uma palavra.

Texto: {TEXTO_ANALISAR}"""

FEW_SHOT = f"""Classifique o sentimento do texto como POSITIVO, NEUTRO ou NEGATIVO.
Responda apenas com uma palavra.

Texto: O pedido chegou antes do prazo e veio muito bem embalado.
Resposta: POSITIVO

Texto: O produto cumpre o que promete, sem surpresas.
Resposta: NEUTRO

Texto: {TEXTO_ANALISAR}
Resposta:"""


def invocar(prompt: str) -> str | None:
    """Chama o Bedrock (invoke_model) e devolve o texto gerado."""
    try:
        client = boto3.client("bedrock-runtime", region_name=REGION)
        response = client.invoke_model(
            modelId=MODEL_ID,
            body=(
                '{"prompt": "'
                + prompt.replace('"', '\\"').replace("\n", "\\n")
                + '", "inferenceConfig": {"maxTokens": 50, '
                + '"temperature": 0.2}}'
            ),
            contentType="application/json",
            accept="application/json",
        )
        import json
        data = json.loads(response["body"].read())
        return data.get("outputText") or data.get("results", [{}])[0].get("outputText")
    except Exception as e:
        print(f"[ERRO] Chamada ao Bedrock falhou: {e}")
        return None


def main() -> None:
    print("=== Comparacao de prompt engineering (Bedrock) ===\n")

    if MODEL_ID == "SEU_MODEL_ID_AQUI":
        print("[AVISO] Edite MODEL_ID e rode labs/bedrock-listing.py antes.")
        return

    for nome, prompt in [("ZERO-SHOT", ZERO_SHOT), ("FEW-SHOT", FEW_SHOT)]:
        print(f"--- {nome} ---")
        print(f"Prompt enviado:\n{prompt}\n")
        saida = invocar(prompt)
        print(f"Resposta do modelo: {saida}\n")

    print("Observacao (cai na prova): few-shot costuma melhorar formato e tom;")
    print("temperature baixa deixa a resposta mais deterministica. Ajuste conforme a tarefa.")


if __name__ == "__main__":
    main()

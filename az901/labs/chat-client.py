"""
Exemplo mínimo de chat completion usando Azure AI Foundry SDK.
Necessário: pip install azure-ai-projects python-dotenv
"""

import os
from dotenv import load_dotenv
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

load_dotenv()

# Conexão via connection string do projeto no Foundry
# Formato: <region>.api.ml.azure.com;subscription_id=<id>;resource_group=<rg>;project_name=<proj>
project_client = AIProjectClient.from_connection_string(
    conn_str=os.getenv("AZURE_FOUNDRY_CONNECTION_STRING",
                       "eastus.api.ml.azure.com;subscription_id=00000000-0000-0000-0000-000000000000;"
                       "resource_group=my-rg;project_name=my-project"),
    credential=DefaultAzureCredential()
)

# Envia um prompt simples e exibe a resposta
response = project_client.infer_chat(
    messages=[
        {"role": "system", "content": "Você é um assistente especialista em Azure AI."},
        {"role": "user", "content": "Explique o que é o Azure AI Foundry em uma frase."}
    ],
    model="gpt-4o",
    max_tokens=200
)

print("Resposta do modelo:")
print(response["choices"][0]["message"]["content"])

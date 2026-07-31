"""
Prompt multimodal com GPT-4o (texto + imagem).
Necessário: pip install openai python-dotenv
"""

import os
from dotenv import load_dotenv
from openai import AzureOpenAI

load_dotenv()

# Configuração do Azure OpenAI (deploy do GPT-4o no Foundry ou AI Studio)
client = AzureOpenAI(
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT",
                             "https://my-openai-resource.openai.azure.com"),
    api_key=os.getenv("AZURE_OPENAI_KEY", "my-openai-key"),
    api_version="2024-10-21"
)

# Envia texto + URL de imagem em uma única requisição
response = client.chat.completions.create(
    model="gpt-4o",  # nome do deployment no Azure
    messages=[
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "Descreva esta imagem em detalhes. Em português."},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/4/47/PNG_transparency_demonstration_1.png/300px-PNG_transparency_demonstration_1.png"
                    }
                }
            ],
        }
    ],
    max_tokens=500
)

print("Descrição gerada pelo modelo:")
print(response.choices[0].message.content)

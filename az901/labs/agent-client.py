"""
Exemplo de agente autônomo com Azure AI Agent Service.
Necessário: pip install azure-ai-projects python-dotenv
"""

import os
import time
from dotenv import load_dotenv
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

load_dotenv()

# Cria o client do projeto Foundry
project_client = AIProjectClient.from_connection_string(
    conn_str=os.getenv("AZURE_FOUNDRY_CONNECTION_STRING",
                       "eastus.api.ml.azure.com;subscription_id=00000000-0000-0000-0000-000000000000;"
                       "resource_group=my-rg;project_name=my-project"),
    credential=DefaultAzureCredential()
)

# 1. Cria um agente com instruções de sistema
agent = project_client.agents.create_agent(
    model="gpt-4o",
    name="assistente-az901",
    instructions="Você é um tutor de certificação Azure. Responda de forma didática e em português."
)
print(f"Agente criado: {agent.id}")

# 2. Cria uma thread de conversa
thread = project_client.agents.create_thread()
print(f"Thread criada: {thread.id}")

# 3. Adiciona uma mensagem do usuário
message = project_client.agents.create_message(
    thread_id=thread.id,
    role="user",
    content="O que preciso estudar para a certificação AI-901?"
)
print(f"Mensagem do usuário enviada: {message.id}")

# 4. Executa o agente na thread
run = project_client.agents.create_run(
    thread_id=thread.id,
    assistant_id=agent.id
)

# Aguarda a conclusão (polling manual)
while run.status in ("queued", "in_progress", "requires_action"):
    time.sleep(1)
    run = project_client.agents.get_run(thread_id=thread.id, run_id=run.id)

# Recupera as mensagens da thread após a execução
messages = project_client.agents.list_messages(thread_id=thread.id)

# Exibe a resposta do assistente
for msg in messages.data:
    if msg.role == "assistant":
        for parte in msg.content:
            if parte.type == "text":
                print(f"\nResposta do agente:\n{parte.text.value}")

# Cleanup opcional
# project_client.agents.delete_agent(agent.id)

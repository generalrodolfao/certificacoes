# AWS Certified AI Practitioner (AIF-C01) — Laboratórios de SDK (Python)

Estes arquivos são exemplos de referência para os tópicos práticos da certificação **AWS Certified AI Practitioner (AIF-C01)**.

Os labs cobrem os conceitos mais cobrados da prova:

| Lab | Conceito da prova |
|---|---|
| `bedrock-listing.py` | Amazon Bedrock — listar foundation models disponíveis via boto3 |
| `prompt-comparison.py` | Prompt engineering — zero-shot × few-shot na API do Bedrock (com placeholders) |
| `rag-concepts.py` | RAG (Retrieval Augmented Generation) — conceitos e pipeline, sem boto3 |
| `responsible-ai.py` | IA responsável — checklist de bias, fairness, guardrails e ferramentas |
| `ai-services-map.py` | Mapeamento serviço AWS de IA → caso de uso (flashcards de revisão) |

## Pré-requisitos

- Conta AWS com usuário IAM configurado (credenciais programáticas: Access Key ID + Secret Access Key)
- AWS CLI instalado e configurado (`aws --version`)
- Python 3.10+

## Pacotes necessários

```bash
pip install boto3 python-dotenv awscli
```

## Configuração de credenciais

### Opção 1 — AWS CLI (recomendado)

```bash
aws configure
```

Preencha Access Key ID, Secret Access Key, região (ex.: `us-east-1`) e formato de saída (`json`).

### Opção 2 — Variáveis de ambiente

Crie um arquivo `.env` na raiz deste diretório:

```env
AWS_ACCESS_KEY_ID=<sua-access-key-id>
AWS_SECRET_ACCESS_KEY=<sua-secret-access-key>
AWS_DEFAULT_REGION=us-east-1
```

## Como usar

```bash
python labs/bedrock-listing.py
python labs/prompt-comparison.py
python labs/rag-concepts.py
python labs/responsible-ai.py
python labs/ai-services-map.py
```

> ⚠️ **Custo:** `bedrock-listing.py` é **somente leitura** (não gera custo). `prompt-comparison.py` chama a API do Bedrock e **gera custo por token** — edite os placeholders do modelo, rode poucas vezes e desative se não quiser gastar. Os demais são puramente educacionais (sem boto3).

> ⚠️ **Permissões:** execute com um usuário IAM com as políticas mínimas (`AmazonBedrockFullAccess`, `AmazonSageMakerReadOnlyAccess`) — o princípio do menor privilégio é exatamente o que a prova espera que você aplique.

> 💡 **Dica de prova:** no Bedrock, por padrão os dados de entrada/saída **não são usados para treinar os foundation models** — mas você ainda deve usar Guardrails e evitar enviar dados sensíveis sem necessidade.

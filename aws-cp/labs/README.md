# AWS Certified Cloud Practitioner (CLF-C02) — Laboratórios de SDK (Python)

Estes arquivos são exemplos de referência para os tópicos práticos da certificação **AWS Certified Cloud Practitioner (CLF-C02)**.

Os labs cobrem os conceitos mais cobrados da prova:

| Lab | Conceito da prova |
|---|---|
| `s3-basics.py` | Armazenamento de objetos (S3) e classes de armazenamento |
| `ec2-pricing.py` | Modelos de preço do EC2 (On-Demand, Reserved, Savings Plans, Spot) |
| `iam-overview.py` | IAM: menor privilégio, global, User vs Role |
| `cloudwatch-demo.py` | CloudWatch (métricas) vs CloudTrail (auditoria de API) |
| `responsabilidade-compartilhada.py` | Modelo de Responsabilidade Compartilhada |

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

Preencha Access Key ID, Secret Access Key, região (ex.: `sa-east-1`) e formato de saída (`json`).

### Opção 2 — Variáveis de ambiente

Crie um arquivo `.env` na raiz deste diretório:

```env
AWS_ACCESS_KEY_ID=<sua-access-key-id>
AWS_SECRET_ACCESS_KEY=<sua-secret-access-key>
AWS_DEFAULT_REGION=sa-east-1
```

## Como usar

```bash
python labs/s3-basics.py
python labs/ec2-pricing.py
python labs/iam-overview.py
python labs/cloudwatch-demo.py
python labs/responsabilidade-compartilhada.py
```

> ⚠️ **Custo:** os labs `s3-basics.py` e `ec2-pricing.py` **criam recursos reais** na sua conta (bucket S3 e objeto). Apague os recursos criados após o teste para não gerar custo. Os demais são somente leitura ou puramente educacionais. Como a prova cobra o conceito de `Pay-as-you-go`, lembre-se: a AWS cobra pelo que você usa.

> ⚠️ **Permissões:** execute com um usuário IAM com as políticas mínimas (`AmazonS3FullAccess`, `IAMReadOnlyAccess`, `CloudWatchReadOnlyAccess`) — o princípio do menor privilégio é exatamente o que a prova espera que você aplique.

"""Lab S3 — criar bucket, upload, listar, ler e excluir objetos.

Fixa o conceito de armazenamento de objetos e classes de armazenamento da CLF-C02.
"""

import boto3
from datetime import datetime

BUCKET_SUFFIX = datetime.now().strftime("%Y%m%d%H%M%S")
BUCKET_NAME = f"aws-cp-lab-{BUCKET_SUFFIX}"
FILE_NAME = "arquivo-teste.txt"
FILE_CONTENT = "Estudando AWS Cloud Practitioner (CLF-C02) com boto3!\n"


def main() -> None:
    s3 = boto3.client("s3", region_name="sa-east-1")

    # 1. Cria o bucket. O nome de bucket S3 é único em TODA a AWS (global),
    #    por isso usamos um sufixo de timestamp.
    print(f"[1] Criando bucket: {BUCKET_NAME}")
    s3.create_bucket(
        Bucket=BUCKET_NAME,
        CreateBucketConfiguration={"LocationConstraint": "sa-east-1"},
    )

    # 2. Upload de um objeto.
    #    A classe de armazenamento padrao e 'STANDARD'. Na prova, lembre:
    #    Standard = acesso frequente | Standard-IA = raro, acesso imediato
    #    Glacier = arquivamento barato | Intelligent-Tiering = move automaticamente
    print("[2] Fazendo upload do objeto...")
    s3.put_object(
        Bucket=BUCKET_NAME,
        Key=FILE_NAME,
        Body=FILE_CONTENT,
        StorageClass="STANDARD",
    )

    # 3. Lista os objetos do bucket.
    print("[3] Listando objetos:")
    response = s3.list_objects_v2(Bucket=BUCKET_NAME)
    for obj in response.get("Contents", []):
        print(f"    - {obj['Key']} ({obj['Size']} bytes, {obj['StorageClass']})")

    # 4. Lê o conteúdo do objeto.
    print("[4] Lendo objeto:")
    content = s3.get_object(Bucket=BUCKET_NAME, Key=FILE_NAME)["Body"].read().decode()
    print(f"    Conteudo: {content.strip()}")

    # 5. Exclui o objeto e o bucket (nao deixe recurso na conta).
    print("[5] Excluindo objeto e bucket...")
    s3.delete_object(Bucket=BUCKET_NAME, Key=FILE_NAME)
    s3.delete_bucket(Bucket=BUCKET_NAME)
    print("    Recurso excluido. Sem custo residual.")


if __name__ == "__main__":
    main()

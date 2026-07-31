"""Lab IAM — lista usuarios, roles e politicas anexadas.

Fixa os conceitos de IAM da CLF-C02:
  - IAM e GLOBAL (nao regional) — diferente de S3, VPC etc.
  - Principio do MENOR PRIVILEGIO: conceda apenas a permissao necessaria.
  - IAM User = credenciais de LONGO prazo | IAM Role = credenciais TEMPORARIAS
    (assumida por servicos/apps, sem secret key estatica).
"""

import boto3


def list_users(iam) -> None:
    users = iam.list_users()["Users"]
    print(f"Usuarios IAM: {len(users)}")
    for u in users:
        print(f"  - {u['UserName']} (criado em {u['CreateDate']:%Y-%m-%d})")


def list_roles(iam) -> None:
    roles = iam.list_roles()["Roles"]
    print(f"Roles IAM: {len(roles)}")
    for r in roles:
        print(f"  - {r['RoleName']} (assumivel por: {r['AssumeRolePolicyDocument']['Statement'][0]['Principal']})")


def list_attached_policies(iam) -> None:
    print("Politicas anexadas aos usuarios (ex.: first 10):")
    users = iam.list_users()["Users"]
    count = 0
    for u in users:
        policies = iam.list_attached_user_policies(UserName=u["UserName"])["AttachedPolicies"]
        print(f"  {u['UserName']}: {[p['PolicyName'] for p in policies] or '(nenhuma)'}")
        count += 1
        if count >= 10:
            break


def main() -> None:
    try:
        iam = boto3.client("iam", region_name="us-east-1")  # IAM e global
        list_users(iam)
        print()
        list_roles(iam)
        print()
        list_attached_policies(iam)
    except iam.exceptions.ClientError as exc:  # type: ignore[attr-defined]
        print(f"Sem permissao para listar IAM: {exc}. Aplique IAMReadOnlyAccess no seu usuario.")


if __name__ == "__main__":
    main()

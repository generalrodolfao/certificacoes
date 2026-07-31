"""Lab Responsabilidade Compartilhada — modelo da CLF-C02.

Puramente educacional (sem boto3). Imprime o modelo de responsabilidade
compartilhada, o conceito MAIS cobrado da prova. Baseado na secao 7 do
material-de-estudo.md.

  - AWS   = seguranca DA nuvem (security OF the cloud) — infraestrutura fisica
  - Cliente = seguranca NA nuvem (security IN the cloud) — dados, acesso, config
"""

HEADER = "Recurso | AWS | Cliente"

RESPONSIBILITIES = [
    ("Datacenter fisico, hardware, rede fisica", "sim", "nao"),
    ("Manutencao fisica, refrigeracao, energia", "sim", "nao"),
    ("Hypervisor", "sim", "nao"),
    ("Patches do SO (EC2)", "nao", "sim"),
    ("Patches do SO (RDS/Lambda/S3 gerenciado)", "sim", "nao"),
    ("Configuracao de security groups / NACL", "nao", "sim"),
    ("Dados (em repouso/transito), acesso e criptografia", "nao", "sim"),
    ("Acesso de usuarios (IAM, MFA)", "nao", "sim"),
    ("Configuracao de rede e firewall do cliente", "nao", "sim"),
]


def print_table() -> None:
    col_item = max(len(item) for item, _, _ in RESPONSIBILITIES) + 2
    width = col_item + 7 + 7 + 9
    print("=" * width)
    print("MODELO DE RESPONSABILIDADE COMPARTILHADA".center(width))
    print("=" * width)
    print(f"| {'Recurso':<{col_item}} | {'AWS':^5} | {'Cliente':^5} |")
    print(f"| {'-' * col_item} | {'-' * 5} | {'-' * 5} |")

    for item, aws, client in RESPONSIBILITIES:
        aws_mark = "X" if aws == "sim" else "-"
        client_mark = "X" if client == "sim" else "-"
        print(f"| {item:<{col_item}} | {aws_mark:^5} | {client_mark:^5} |")

    print("=" * width)


def main() -> None:
    print_table()
    print("\nRegra mnemorica:")
    print("  AWS      -> Security OF the cloud  (hardware, virtualizacao, regioes/AZs)")
    print("  Cliente  -> Security IN the cloud  (dados, IAM/MFA, SO, firewall, criptografia)")
    print("\nExcecao: em servicos gerenciados (RDS, Lambda, S3) a AWS assume mais")
    print("camadas (ex.: patches do SO) — o limite muda conforme IaaS/PaaS/SaaS.")


if __name__ == "__main__":
    main()

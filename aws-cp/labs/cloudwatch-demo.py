"""Lab CloudWatch — lista metricas EC2 e alarmes existentes.

Fixa o conceito que MAIS cai na prova sobre observabilidade:
  - CloudWatch = METRICAS/desempenho (CPU, memoria, alarmes, dashboards)
  - CloudTrail  = AUDITORIA de chamadas de API (quem fez o que, quando)
  Nao confunda: um monitora o recurso, o outro audita as acoes.
"""

import boto3


def list_ec2_metrics(cloudwatch) -> None:
    print("Metricas disponiveis (namespace AWS/EC2):")
    metrics = cloudwatch.list_metrics(Namespace="AWS/EC2")["Metrics"]
    seen = set()
    for m in metrics:
        metric_name = m["MetricName"]
        if metric_name not in seen:
            seen.add(metric_name)
            print(f"  - {metric_name}")
    print(f"Total de metricas distintas: {len(seen)}")


def list_alarms(cloudwatch) -> None:
    alarms = cloudwatch.describe_alarms()["MetricAlarms"]
    print(f"\nAlarmes CloudWatch: {len(alarms)}")
    for a in alarms:
        print(f"  - {a['AlarmName']}: {a['StateValue']} (metric: {a['MetricName']})")


def main() -> None:
    try:
        cloudwatch = boto3.client("cloudwatch", region_name="sa-east-1")
        list_ec2_metrics(cloudwatch)
        list_alarms(cloudwatch)
    except cloudwatch.exceptions.ClientError as exc:  # type: ignore[attr-defined]
        print(f"Sem permissao para consultar CloudWatch: {exc}. Aplique CloudWatchReadOnlyAccess.")


if __name__ == "__main__":
    main()

# AWS CLF-C02 Quick Reference — Cola Sheet

**AWS Certified Cloud Practitioner (CLF-C02)** — Foundational, sem pré-requisito (recomendado 6 meses com AWS)
Aprovação: **700/1000** | Duração: **90 min** (+30 min se não-falante nativo de inglês) | **65 questões** (50 pontuadas + 15 não pontuadas)
Idioma: **Português (BR) disponível**

---

## 1. Domínios e Pesos (cai na prova)

| Domínio | Peso |
|---------|------|
| **1. Conceitos de Nuvem** (Cloud Concepts) | 24% |
| **2. Segurança e Conformidade** (Security & Compliance) | 30% |
| **3. Tecnologia e Arquitetura em Nuvem** (Cloud Technology & Architecture) | 34% |
| **4. Cobrança, Preço e Suporte** (Billing, Pricing & Support) | 12% |

Segurança + Arquitetura = **64% da prova**. Tipos: múltipla escolha, múltiplas respostas, cenários práticos.

> ⚠️ Regra de ouro: identifique a **palavra-chave** do enunciado (custo, segurança, escala, serverless, disponibilidade, latência) e escolha a opção que resolve **só** esse problema.

---

## 2. As 6 Vantagens da Nuvem (memorize)

1. **Troque CAPEX por OPEX** — pare de adivinhar capacidade
2. **Economias de escala massivas** — custo por unidade menor
3. **Pare de adivinhar a capacidade** — escale sob demanda
4. **Aumente velocidade e agilidade** — recursos em minutos
5. **Pare de gastar com data centers** — AWS cuida da infra
6. **Seja global em minutos** — implante em várias regiões

---

## 3. CAPEX × OPEX

| CAPEX (on-premises) | OPEX (nuvem) |
|---------------------|--------------|
| Investimento inicial alto | Pagamento mensal variável |
| Custo fixo, previsível | Custo ligado ao consumo |
| Hardware ocioso = dinheiro parado | Pague só o que usar |
| Ativo desvaloriza | Sem ativo para depreciar |

## 4. Modelos de Serviço

| Modelo | Gerencia VOCÊ | Gerencia AWS | Exemplos |
|--------|--------------|--------------|----------|
| **IaaS** | SO, aplicação, dados | Servidor, virtualização, rede, storage | EC2, EBS, VPC |
| **PaaS** | Aplicação e dados | Plataforma, runtime, SO | Elastic Beanstalk, RDS, Lambda |
| **SaaS** | Nada (só usa) | Tudo | WorkDocs, Chime, Rekognition, SES |

> Mnemônico: **IaaS** = você gerencia o "I" (SO pra cima). **PaaS** = plataforma gerenciada. **SaaS** = só usa.

**Deployment models:** Cloud (100% nuvem) · Hybrid (parte on-prem + nuvem) · On-premises (tudo local). **TCO** = compara custo total nuvem × on-prem (hardware, energia, refrigeração, mão de obra).

---

## 5. Responsabilidade Compartilhada (cai SEMPRE)

- **AWS = Security OF the Cloud** (hardware, datacenter, virtualização, hosts, rede física, Regiões/AZs/edge)
- **Cliente = Security IN the Cloud** (dados, apps, IAM, SO, rede/firewall, criptografia, conformidade)

| Recurso | AWS | Cliente |
|---------|-----|---------|
| Datacenter físico, hardware, rede física | ✅ | ❌ |
| Manutenção física, refrigeração, energia | ✅ | ❌ |
| Hypervisor | ✅ | ❌ |
| Patches do SO (EC2) | ❌ | ✅ |
| Patches do SO (RDS / Lambda / S3 gerenciado) | ✅ | ❌ |
| Security Groups / NACL | ❌ | ✅ |
| Dados (repouso/trânsito), acesso, criptografia | ❌ | ✅ |
| IAM, MFA | ❌ | ✅ |

> Serviços abstratos (S3, DynamoDB, Lambda, RDS) → AWS gerencia mais camadas. **IaaS/PaaS/SaaS muda o limite.**

---

## 6. Infraestrutura Global

```
Região (Region) → Zonas de Disponibilidade (AZs) → Edge Locations
```

| Componente | O que é |
|------------|---------|
| **Region** | Área geográfica com 2+ AZs (ex.: sa-east-1 = São Paulo) |
| **AZ** | Data center isolado (energia/rede/refrigeração independentes) |
| **Edge Location** | PoP para **CloudFront (CDN)** e DNS Route 53 — cache, baixa latência |
| **Local Zones** | Perto de metrópoles — latência muito baixa |
| **Wavelength** | Computação em datacenters de provedores 5G |
| **GovCloud / China** | Regiões com requisitos de soberania |

**Escolher região por:** conformidade/legal · latência · preço · serviços disponíveis.
**HA = replicar em múltiplas AZs** (não 1). **DR = replicar entre regiões.**

---

## 7. Serviço → Quando Usar

| Serviço | Quando usar |
|---------|-------------|
| **EC2** | VM sob demanda, controle total do SO (IaaS) |
| **Lambda** | Código serverless, paga por invocação |
| **S3** | Objetos: arquivos, backups, site estático, data lake — ilimitado, 11 noves |
| **S3 Glacier** | Backup de longo prazo barato (retrieve demora) |
| **EBS** | Disco de EC2 (bloco, preso à AZ) |
| **EFS** | Filesystem NFS compartilhado (multi-AZ) |
| **RDS** | Banco relacional gerenciado (MySQL, PostgreSQL, Oracle, SQL Server) |
| **Aurora** | Relacional compatível MySQL/PostgreSQL, 5x mais rápido |
| **DynamoDB** | NoSQL key-value, serverless, escala massiva, <10ms |
| **Redshift** | Data warehouse, analytics em grandes volumes |
| **ElastiCache** | Cache em memória (Redis/Memcached) |
| **CloudFront** | CDN global (edge locations, integra WAF/Shield) |
| **Route 53** | DNS gerenciado + roteamento (failover, latência) |
| **VPC / IGW / NAT** | Rede isolada / porta pra internet / saída privada sem entrada |
| **CloudTrail** | Auditoria de **chamadas de API** (quem fez o quê) |
| **CloudWatch** | **Métricas, logs, alarmes** (desempenho) |
| **AWS Config** | **Conformidade de configuração** ao longo do tempo |
| **GuardDuty** | **Detecção de ameaças** (logs, ML) |
| **WAF / Shield** | Firewall HTTP(S) / anti-DDoS |
| **Artifact** | **Relatórios de conformidade** (SOC, ISO, PCI, HIPAA) |
| **Trusted Advisor** | Recomendações de boas práticas (custo/segurança/perf/HA/limites) |
| **Cost Explorer** | Analisa gastos (gráficos, sem custo extra) |
| **AWS Budgets** | Orçamento + alarme de custo (email) |
| **Pricing Calculator** | Estima custo **antes** de criar |
| **SNS** | Pub/sub — **push** de notificações (email/SMS/Lambda) |
| **SQS** | **Fila (pull)** — desacopla componentes |
| **EventBridge** | Roteamento de eventos entre serviços |
| **SES** | Envio de email em escala |
| **Organizations / SCP** | Multi-contas, Consolidated Billing, políticas de limite |
| **Snow Family** | Transferência física (Snowcone, Snowball Edge, Snowmobile) |
| **DMS** | Migra bancos p/ RDS com mínimo downtime |

---

## 8. Preço EC2 (4 modelos + 1)

| Modelo | Desconto | Flexibilidade | Uso ideal |
|--------|----------|---------------|-----------|
| **On-Demand** | — | Máxima | Imprevisível, testes |
| **Reserved (RI)** | Até 72% | Baixa (1/3 anos) | Carga previsível e estável |
| **Savings Plans** | Até 72% | Alta (compromisso $/h) | Flexível entre serviços |
| **Spot** | Até 90% | Interrompível | Batch, tolerante a interrupção |
| **Dedicated Hosts** | Mais caro | — | Compliance / trazer licença |

> Spot ≠ tudo: só cargas tolerantes a interrupção. RI ≠ imprevisível: é para carga estável.

---

## 9. Classes S3 (memorize a ordem)

| Classe | Custo | Acesso |
|--------|-------|--------|
| **Standard** | Alto | Frequente |
| **Intelligent-Tiering** | Médio | Automático entre tiers |
| **Standard-IA** | Médio | Raro, acesso imediato |
| **One Zone-IA** | Menor | Recriável, 1 AZ |
| **Glacier Instant Retrieval** | Baixo | Arquivo, acesso em ms |
| **Glacier Flexible Retrieval** | Baixo | Arquivo, minutos–horas |
| **Glacier Deep Archive** | Menor | Arquivo, 12h+ |

> **Lifecycle policies:** mover objetos automaticamente (Standard → IA → Glacier).

**Free Tier:** 12 meses — EC2 t2.micro/t3.micro (750h/mês), RDS db.t3.micro, EBS 30GB. Sempre grátis — S3 1GB, 1M Lambda/mês, CloudWatch 5GB.

---

## 10. Planos de Suporte (memorize)

| Plano | Custo | Característica-chave |
|-------|-------|----------------------|
| **Basic** | Grátis | Docs, fórum, Trusted Advisor (7 checks) |
| **Developer** | ~$29/mês | Email em business hours, 1 pessoa |
| **Business** | ~$100/mês | **24/7 completo**, TA completo, Health API, <1h p/ impacto |
| **Enterprise On-Ramp** | ~$5.5k/mês | **Concierge** + TAMs (pool), Well-Architected reviews |
| **Enterprise** | ~$15k/mês | **TAM dedicado** + Concierge, **15 min** p/ impacto crítico |

> **Dica de prova:** TAM → **Enterprise** · Concierge → **Enterprise/On-Ramp** · TA completo + 24/7 → **Business** · grátis → **Basic**.

---

## 11. Well-Architected — 6 Pilares (acrônimo CORPS)

| Pilar | Foco | Exemplos |
|-------|------|----------|
| **C**ost Optimization | Evitar gasto desnecessário | Spot, right-sizing, Savings Plans |
| **O**perational Excellence | Operação e monitoramento | CloudWatch, CloudTrail, IaC |
| **R**eliability | Recuperação e disponibilidade | Multi-AZ, backups, Auto Scaling |
| **P**erformance Efficiency | Uso eficiente | Serverless, right-sizing, caching |
| **S**ecurity | Proteção de dados e acesso | IAM, MFA, WAF, least privilege |
| **S**ustainability | Impacto ambiental | Eficiência energética, serverless |

**CAF:** perspectivas Business, People, Governance, Platform, Security, Operations.

---

## 12. Palavra-chave → Serviço

| Cenário (palavra-chave) | Resposta |
|--------------------------|----------|
| Banco relacional gerenciado | **RDS / Aurora** |
| NoSQL, escala massiva, serverless | **DynamoDB** |
| Analytics / data warehouse | **Redshift** |
| Cache p/ acelerar | **ElastiCache** |
| CDN, baixa latência global | **CloudFront** |
| DNS, registrar domínio | **Route 53** |
| VM com controle de SO | **EC2** |
| Código sem servidor | **Lambda** |
| Containers | **ECS / EKS / Fargate** |
| Deploy automático (PaaS) | **Elastic Beanstalk** |
| Objetos / backup / data lake | **S3** |
| Backup longo prazo barato | **Glacier** |
| Disco de instância | **EBS** |
| Filesystem compartilhado | **EFS** |
| Migrar dados offline gigantes | **Snowball / Snowmobile** |
| Quem fez o quê (API) | **CloudTrail** |
| Métricas/alarmes | **CloudWatch** |
| Detectar ameaças | **GuardDuty** |
| DDoS / Web app firewall | **WAF / Shield** |
| Relatórios de conformidade | **Artifact** |
| Boas práticas / custo | **Trusted Advisor** |
| Verificar configuração | **AWS Config** |
| Custos por serviço/time | **Cost Explorer** |
| Orçamento com alarme | **Budgets** |
| Estimar antes de criar | **Pricing Calculator** |
| Email em escala | **SES** |
| Notificações push | **SNS** |
| Fila desacoplada | **SQS** |
| Chatbot | **Lex** |
| Texto → fala | **Polly** |
| Fala → texto | **Transcribe** |
| Imagem/vídeo | **Rekognition** |
| ML completo | **SageMaker** |
| Workflow / orquestração | **Step Functions** |
| Infra via template | **CloudFormation** |

---

## 13. Erros Comuns (não caia nesses)

1. **CloudTrail × CloudWatch** — Trail = quem fez (auditoria) · Watch = como está (métricas)
2. **SG × NACL** — SG = nível instância, **stateful** · NACL = nível sub-rede, **stateless**
3. **IAM User × Role** — user = credenciais de longo prazo · role = temporária (assumida)
4. **Spot para tudo** ✗ — só cargas tolerantes a interrupção
5. **RI para imprevisível** ✗ — RI é para carga previsível
6. **Route 53 × CloudFront** — Route 53 = DNS · CloudFront = CDN
7. **AWS protege os dados do cliente** ✗ — dados e acesso são do cliente
8. **Snapshot × Multi-AZ** — snapshot = point-in-time · Multi-AZ = HA contínua

**Estratégia de prova:** leia a última frase primeiro → identifique o objetivo → elimine quem resolve problema errado → cuidado com NEVER/ALWAYS/ONLY → revise o que ficou em branco.

---

## 14. Recursos Rápidos

| Recurso | Link |
|---------|------|
| Página do exame | https://aws.amazon.com/certification/certified-cloud-practitioner/ |
| AWS Skill Builder | https://skillbuilder.aws/ |
| Pricing Calculator | https://calculator.aws/ |
| Simulado deste repo | `index.html` (40 questões) |
| Slides de revisão | `estudo.html` |

# Guia de Estudo — AWS Certified Cloud Practitioner (CLF-C02)

> **Certificação:** AWS Certified Cloud Practitioner (CLF-C02)
> **Nível:** Foundational (não exige experiência prévia)
> **Duração da prova:** 90 minutos (+30 min extras para quem não é falante nativo de inglês)
> **Número de questões:** 65 (50 valem nota + 15 não pontuadas)
> **Nota de corte:** 700 / 1000
> **Idioma:** Inglês, Japonês, Coreano, Chinês, **Português (Brasil)**, etc.
> **Pré-requisito:** Nenhum. Recomendado 6 meses de exposição à AWS.

---

## Índice

1. [Visão Geral e Domínios da Prova](#1-visão-geral-e-domínios-da-prova)
2. [Conceitos de Nuvem (24%)](#2-conceitos-de-nuvem-24)
3. [Segurança e Conformidade (30%)](#3-segurança-e-conformidade-30)
4. [Tecnologia e Arquitetura em Nuvem (34%)](#4-tecnologia-e-arquitetura-em-nuvem-34)
5. [Cobrança, Preço e Suporte (12%)](#5-cobrança-preço-e-suporte-12)
6. [Well-Architected Framework](#6-well-architected-framework)
7. [Modelo de Responsabilidade Compartilhada](#7-modelo-de-responsabilidade-compartilhada)
8. [Cenários Práticos de Prova](#8-cenários-práticos-de-prova)
9. [Recursos Oficiais de Estudo](#9-recursos-oficiais-de-estudo)

---

## 1. Visão Geral e Domínios da Prova

A CLF-C02 foi atualizada e passou a dar **mais peso à segurança (30%)** e à **arquitetura de tecnologia (34%)**, deixando os conceitos de nuvem puros com menos peso que antes.

| Domínio | Peso |
|---------|------|
| **1. Conceitos de Nuvem** (Cloud Concepts) | 24% |
| **2. Segurança e Conformidade** (Security and Compliance) | 30% |
| **3. Tecnologia e Arquitetura em Nuvem** (Cloud Technology and Architecture) | 34% |
| **4. Cobrança, Preço e Suporte** (Billing, Pricing, and Support) | 12% |

**Tipos de questão:** múltipla escolha (1 resposta), múltiplas respostas (marque 2 ou 3), cenários práticos com contexto (ex.: "uma empresa quer reduzir custos, qual a melhor opção?").

> ⚠️ **Regra de ouro para cenários:** identifique a **palavra-chave** no enunciado (ex.: "custo", "segurança", "escala", "sem servidor", "alta disponibilidade", "latência") e escolha a opção que resolva exatamente esse problema — sem querer resolver problemas que não foram pedidos.

---

## 2. Conceitos de Nuvem (24%)

### 2.1 O que é computação em nuvem

- **On-demand delivery:** computação sob demanda (servidores, armazenamento, banco de dados, rede) pela internet
- **Pay-as-you-go:** pague somente pelo que usar, sem custo fixo inicial
- **Economy of scale:** a AWS compra infraestrutura em escala massiva e repassa o menor custo unitário ao cliente

### 2.2 As 6 vantagens da computação em nuvem (memorize)

1. **Troque capital fixo (CAPEX) por variável (OPEX)** — pare de adivinhar capacidade
2. **Beneficie-se de economias de escala massivas** — custo por unidade menor
3. **Pare de adivinhar a capacidade** — escale para cima/baixo sob demanda
4. **Aumente velocidade e agilidade** — novos recursos em minutos
5. **Pare de gastar dinheiro mantendo data centers** — AWS cuida da infraestrutura
6. **Seja global em minutos** — implante em várias regiões facilmente

### 2.3 CAPEX x OPEX

| CAPEX (On-premises) | OPEX (Nuvem) |
|---|---|
| Investimento inicial alto (hardware, datacenter) | Pagamento mensal variável conforme uso |
| Custos fixos e previsíveis | Custo variável ligado ao consumo |
| Hardware ocioso = dinheiro parado | Pague somente o que usar |
| Desvalorização do ativo | Sem ativo para depreciar |

### 2.4 Modelos de implantação

| Modelo | Descrição | Quando usar |
|---|---|---|
| **Cloud (100% nuvem)** | Tudo rodando na AWS | Startups, cargas elásticas |
| **Hybrid (híbrido)** | Parte on-premises + parte nuvem | Legado + sensibilidade de dados, migração gradual |
| **On-premises (privado/local)** | Tudo no próprio datacenter | Requisitos regulatórios rígidos, dados altamente sensíveis |

### 2.5 Modelos de serviço

| Modelo | Gerencia você | Gerencia AWS | Exemplo AWS |
|---|---|---|---|
| **IaaS** | Sistema operacional, aplicação, dados | Servidor físico, virtualização, rede, armazenamento | EC2, EBS, VPC |
| **PaaS** | Somente aplicação e dados | Plataforma (runtime, SO, servidor) | Elastic Beanstalk, RDS, Lambda (serverless) |
| **SaaS** | Nada (só uso) | Tudo | Amazon WorkDocs, Chime, Rekognition, SES |

> 💡 **Regra mnemônica:** IaaS = você gerencia o "I" (infra do SO pra cima). SaaS = você só usa. PaaS = plataforma gerenciada.

### 2.6 TCO (Total Cost of Ownership)

- Ferramenta/comparação para estimar o **custo total** de uma carga na nuvem vs on-premises
- Considera: hardware, software, manutenção, energia, refrigeração, espaço físico, mão de obra
- Geralmente a nuvem reduz o TCO por eliminar capEx de datacenter

### 2.7 Infraestrutura como código (conceito)

- Definir e provisionar infraestrutura por código (ex.: AWS CloudFormation, Terraform)
- Resultado: repetível, versionável, menos erro humano

---

## 3. Segurança e Conformidade (30%)

### 3.1 Modelo de Responsabilidade Compartilhada (cai SEMPRE)

```
┌─────────────────────────────────────────────────┐
│ CLIENTE (Security IN the Cloud)                 │
│ - Dados do cliente                              │
│ - Plataforma, aplicações, identidade e acesso   │
│ - Configuração de SO, rede e firewall           │
│ - Criptografia de dados                          │
│ - Conformidade conforme o tipo de dado          │
├─────────────────────────────────────────────────┤
│ AWS (Security OF the Cloud)                     │
│ - Hardware: datacenters, servidores físicos     │
│ - Virtualização, hosts, rede física             │
│ - Regiões, AZs, edge locations                  │
│ - Segurança física das instalações              │
└─────────────────────────────────────────────────┘
```

- **AWS é responsável pela SEGURANÇA DA nuvem** (security of the cloud)
- **Cliente é responsável pela SEGURANÇA NA nuvem** (security in the cloud)
- Exceção notável: para serviços **abstratos** (S3, DynamoDB, Lambda, RDS gerenciado), a AWS gerencia mais a camada (ex.: patches do SO no RDS/Lambda)
- Depende do serviço: **SaaS/IaaS/PaaS muda o limite da responsabilidade**

### 3.2 IAM (Identity and Access Management)

| Recurso | Descrição |
|---|---|
| **IAM User** | Identidade de longo prazo para pessoa/aplicação |
| **IAM Group** | Coleção de usuários; herdam políticas em conjunto |
| **IAM Role** | Identidade temporária com permissões (assumida por serviços, apps, cross-account) — SEM credenciais de longo prazo |
| **IAM Policy** | Documento JSON que define permissões (Allow/Deny) |
| **MFA** | Autenticação multifator — segunda camada de proteção |
| **Root User** | Conta dona (criador). Usar apenas para tarefas específicas. Habilitar MFA no root! |
| **Access Key ID + Secret Access Key** | Credenciais programáticas (CLI/SDK). Nunca compartilhar |
| **IAM Password Policy** | Força complexidade de senha na conta |

**Regras importantes:**
- Aplicar **princípio do menor privilégio** (least privilege)
- **IAM é global** (não é regional)
- Sempre recomendar MFA no usuário root
- Roles são preferíveis a users de longo prazo para aplicações/serviços

### 3.3 Prevenção, Detecção e Auditoria

| Serviço | Categoria | Função |
|---|---|---|
| **AWS WAF** | Preventivo | Web Application Firewall — filtra tráfego HTTP(S), protege contra SQL injection, XSS |
| **AWS Shield** | Preventivo | Proteção contra DDoS (Standard grátis / Advanced pago) |
| **IAM** | Preventivo | Controle de acesso |
| **Security Groups** | Preventivo | Firewall virtual do EC2 (nível instância) |
| **Network ACLs (NACL)** | Preventivo | Firewall de sub-rede (nível VPC) |
| **AWS GuardDuty** | Detecção | Detecta ameaças e comportamento malicioso contínuo (análise de logs) |
| **AWS Inspector** | Detecção | Varre vulnerabilidades em EC2/containers (automatizado) |
| **Amazon Macie** | Detecção | Descobre e protege **dados sensíveis** no S3 (ex.: PII) usando ML |
| **AWS Config** | Auditoria | Monitora configuração e compliance dos recursos ao longo do tempo |
| **CloudTrail** | Auditoria | Registra **todas as chamadas de API** (quem fez o quê, quando) — auditoria de ações |
| **CloudWatch** | Observabilidade | Métricas, logs, alarmes de performance |

> 💡 **Não confunda:** CloudTrail registra **ações de API (quem fez)**; CloudWatch monitora **desempenho de recursos**; Config verifica **conformidade de configuração**; GuardDuty **detecta ameaças**.

### 3.4 Criptografia e Gerenciamento de Chaves

| Serviço | Função |
|---|---|
| **AWS KMS (Key Management Service)** | Cria, rotaciona e gerencia chaves de criptografia (CMKs); integra com S3, EBS, RDS |
| **AWS CloudHSM** | Hardware Security Module dedicado — chaves em hardware físico |
| **SSE-S3** | Criptografia do lado do servidor no S3 (gerenciada por chaves da AWS) |
| **SSE-KMS** | Criptografia no S3 com chaves gerenciadas pelo KMS (mais controle) |
| **SSE-C** | Criptografia no S3 com chaves fornecidas pelo cliente |
| **Client-side encryption** | Cliente criptografa antes de enviar para a AWS |
| **In transit vs At rest** | Em trânsito = HTTPS/TLS; em repouso = criptografia no armazenamento |

### 3.5 Organização e Governança

| Serviço | Função |
|---|---|
| **AWS Organizations** | Gerencia múltiplas contas; **Consolidated Billing**; aplica **SCPs** (Service Control Policies) |
| **SCP (Service Control Policy)** | Restringe permissões no nível da organização/OU (limite para todas as contas) |
| **AWS Control Tower** | Provisiona e governa um "landing zone" multi-account |
| **AWS Artifact** | Portal de **relatórios de conformidade** e acordos (SOC, ISO, PCI, HIPAA) — baixar evidências |
| **AWS Service Catalog** | Catálogo de serviços/TI aprovados para criação em self-service |

### 3.6 Programas de Conformidade

- **AWS Artifact:** acesso a relatórios de auditoria (SOC 1/2/3, ISO 9001/27001), acordos de conformidade (HIPAA BAA)
- **Compliance programs:** SOC, PCI DSS, HIPAA, FedRAMP, GDPR, ISO, CSA STAR
- **AWS Compliance Center / AWS Config:** verificar conformidade de recursos
- **Criptografia por padrão:** Amazon EBS, S3, RDS criptografados (SSE)
- **Teste de penetração:** permitido em serviços e regiões específicos sem autorização prévia (lista publicada pela AWS)

### 3.7 Suporte de Segurança ao Cliente

- **AWS Trusted Advisor:** recomendações de boas práticas em **custo, performance, segurança, tolerância a falhas e limites de serviço** (7 verificações básicas grátis; completo no Business/Enterprise)
- **AWS Shield Standard:** DDoS proteção incluída (gratuito)
- **AWS Well-Architected:** avaliação de arquitetura
- **Amazon GuardDuty** integrado ao **Security Hub** (visão central de segurança)

---

## 4. Tecnologia e Arquitetura em Nuvem (34%)

### 4.1 Infraestrutura Global

```
Região (Region) → Zonas de Disponibilidade (AZs) → Edge Locations (Locais de Borda)
```

| Componente | O que é |
|---|---|
| **Region** | Área geográfica com 2+ AZs (ex.: us-east-1, sa-east-1 — São Paulo) |
| **Availability Zone (AZ)** | Data center isolado (independente: energia, rede, refrigeração) dentro da região |
| **Edge Location** | Ponto de presença para **CloudFront (CDN)** e DNS Route 53 — menor latência, cache |
| **Points of Presence (PoP)** | Rede de edge locations + regional caches |
| **AWS Local Zones** | Próximas de áreas metropolitanas para latência muito baixa |
| **AWS Wavelength** | Computação em data centers de provedores 5G (edge para 5G) |
| **GovCloud / China** | Regiões com requisitos de soberania específicos |

**Conceitos importantes:**
- Escolher região considerando: **conformidade/legal, latência para usuários, preço e disponibilidade de serviços**
- **ALTA DISPONIBILIDADE:** replicar recursos em múltiplas AZs (não apenas uma)
- **DR (Disaster Recovery):** replicar entre regiões
- Região por padrão pode variar; cada região tem preços diferentes

### 4.2 Computação

| Serviço | Tipo | Uso |
|---|---|---|
| **EC2** | VM (IaaS) | Servidores virtuais sob demanda, controle total do SO |
| **EC2 Auto Scaling** | Automático | Escala instâncias conforme demanda (mín/máx/desejado) |
| **Elastic Load Balancer (ELB)** | Balanceamento | Distribui tráfego entre instâncias/AZs |
| **Lambda** | Serverless | Funções de código (sem gerenciar servidor) — pague por invocação |
| **ECS / EKS** | Containers | Executa containers (Docker) — ECS próprio / EKS Kubernetes |
| **Fargate** | Serverless containers | Roda containers sem gerenciar instâncias |
| **Elastic Beanstalk** | PaaS | Deploy automatizado de aplicações (foco no código) |
| **Lightsail** | Simples | VPS simples para iniciantes com preço fixo |
| **Batch** | Lote | Computação em lote (jobs) |

**Pricing de EC2 (memorize as 4 opções):**

| Opção | Custo | Uso |
|---|---|---|
| **On-Demand** | Mais alto (sem compromisso) | Cargas imprevisíveis, testes |
| **Reserved Instance (RI)** | Até 72% mais barato (1 ou 3 anos) | Carga previsível e estável |
| **Savings Plans** | Até 72% (compromisso $/h) | Flexível entre serviços |
| **Spot Instances** | Até 90% mais barato | Cargas tolerantes a interrupção (batch, testes) |
| **Dedicated Hosts** | Mais caro | Compliance/licenças (traga sua licença, sockets) |

### 4.3 Armazenamento

| Serviço | Tipo | Uso |
|---|---|---|
| **S3 (Simple Storage Service)** | Objeto | Arquivos, imagens, backups, site estático, data lake — **ilimitado**, 11 noves de durabilidade |
| **S3 Glacier** | Arquivo frio | Backup de longo prazo (retrieve demora) — mais barato |
| **EBS (Elastic Block Store)** | Bloco | Discos de EC2 (persistentes, 1 por AZ) |
| **EFS (Elastic File System)** | Arquivo compartilhado | Filesystem NFS compartilhado entre EC2 (multi-AZ) |
| **FSx** | Arquivo gerenciado | Windows File Server, Lustre (HPC) |
| **Snow Family** | Transferência física | Snowcone, Snowball Edge, Snowmobile — mover dados fisicamente quando internet não basta |
| **Storage Gateway** | Híbrido | Conecta on-premises ao armazenamento AWS (cache local) |

**Classes de armazenamento S3 (memorize as principais):**

| Classe | Custo | Acesso |
|---|---|---|
| **S3 Standard** | Alto | Frequente |
| **S3 Intelligent-Tiering** | Médio | Automático entre tiers (monitora padrão de acesso) |
| **S3 Standard-IA** | Médio | Raro, acesso imediato |
| **S3 One Zone-IA** | Menor | Dados recriáveis em 1 AZ |
| **S3 Glacier Instant Retrieval** | Baixo | Arquivamento com acesso em ms |
| **S3 Glacier Flexible Retrieval** | Baixo | Arquivo (minutos-horas) |
| **S3 Glacier Deep Archive** | Menor | Arquivo (12h+) |

> 💡 **S3 lifecycle policies:** mover objetos automaticamente entre classes (ex.: Standard → IA → Glacier).

### 4.4 Banco de Dados

| Serviço | Tipo | Uso |
|---|---|---|
| **RDS** | Relacional gerenciado | MySQL, PostgreSQL, MariaDB, Oracle, SQL Server — gerenciado (patch, backup) |
| **Aurora** | Relacional | Compatível MySQL/PostgreSQL, 5x mais rápido, alta disponibilidade |
| **DynamoDB** | NoSQL (key-value) | Serverless, escala massiva, latência <10ms |
| **ElastiCache** | Cache em memória | Redis / Memcached — acelera leituras |
| **Redshift** | Data warehouse | Analytics em grandes volumes (SQL) |
| **DocumentDB** | NoSQL (documentos) | Compatível com MongoDB |
| **Neptune** | Grafo | Relações complexas (redes sociais, fraudes) |
| **QLDB** | Ledger | Registro imutável e verificável (transações) |
| **Timestream** | Time-series | IoT, sensores |

**Escolher banco:** dados estruturados/relacionais → RDS/Aurora; esquema flexível/escala massiva → DynamoDB; analytics pesado → Redshift; cache → ElastiCache; documentos → DocumentDB.

### 4.5 Rede e Entrega de Conteúdo

| Serviço | Função |
|---|---|
| **VPC (Virtual Private Cloud)** | Rede virtual isolada dentro da conta AWS |
| **Subnets** | Divisões da VPC (pública/privada) por AZ |
| **Internet Gateway (IGW)** | Conecta VPC à internet |
| **NAT Gateway** | Permite que recursos privados acessem internet (sem receber conexões) |
| **Route 53** | DNS gerenciado + roteamento (failover, latência, geoproximidade, weighted) |
| **CloudFront** | CDN global (cache em edge locations, acelera conteúdo estático e dinâmico, integra com WAF e Shield) |
| **Elastic Load Balancer** | Distribui tráfego (ALB HTTP/S, NLB TCP/UDP, GWLB) |
| **VPN** | Tunel criptografado site-to-site para a AWS |
| **Direct Connect** | Conexão física dedicada e privada (mais rápida/estável que internet, porém cara) |
| **API Gateway** | Cria e gerencia APIs REST/WebSocket |
| **Global Accelerator** | Melhora performance global via edge locations + IPs estáticos |
| **Transit Gateway** | Roteamento central entre VPCs e on-premises |

**VPN x Direct Connect:** VPN = internet + túnel (barato, instável); Direct Connect = linha física dedicada (rápido, caro).

### 4.6 Serverless (conceito)

- **Lambda:** funções; **DynamoDB:** banco; **API Gateway:** API; **S3:** armazenamento estático; **SNS/SQS:** mensageria
- Vantagens: sem provisionamento de servidores, escala automática, cobrança por uso
- Modelo de cobrança Lambda: número de invocações + duração (GB-segundos)

### 4.7 Mensageria e Integração

| Serviço | Função |
|---|---|
| **SQS** | Fila de mensagens (pull) — desacopla componentes |
| **SNS** | Pub/sub — push de notificações (email, SMS, Lambda) |
| **EventBridge** | Roteamento de eventos entre serviços |
| **Step Functions** | Orquestração de workflows |
| **SES** | Envio de email em escala |

### 4.8 Migração e Transformação Digital

| Serviço | Função |
|---|---|
| **Migration Hub** | Acompanha toda a migração em um lugar |
| **Application Discovery Service** | Descobre cargas no datacenter (AWS Migration Evaluator) |
| **Application Migration Service (MGN)** | Rehost (lift-and-shift) de servidores |
| **Database Migration Service (DMS)** | Migra bancos para RDS com mínimo downtime |
| **Server Migration Service** | Migra VMs |
| **DataSync** | Transferência de dados entre on-premises e AWS |
| **Snow Family** | Migração física offline |
| **CloudEndure (MGN)** | DR contínuo com replicação |

**Estratégias de migração (as "6 Rs"):**
1. **Rehost** (lift-and-shift) — mais rápida, pouco redesenho
2. **Replatform** (lift-tinker) — muda pouco (ex.: RDS)
3. **Refactor/Re-architect** — reescreve para nuvem (serverless)
4. **Repurchase** (drop-and-shop) — troca por SaaS
5. **Retain** — manter on-premises
6. **Retire** — desligar o que não serve

### 4.9 IA/ML e Dados

| Serviço | Função |
|---|---|
| **SageMaker** | Plataforma completa de ML (treinar, deploy) |
| **Amazon Lex** | Chatbots (voz e texto) — mesmo motor da Alexa |
| **Polly** | Texto → fala (TTS) |
| **Transcribe** | Fala → texto (STT) |
| **Translate** | Tradução automática |
| **Comprehend** | NLP: análise de sentimentos, entidades |
| **Rekognition** | Visão computacional: imagens, vídeo, faces |
| **Forecast** | Previsão de séries temporais |
| **Textract** | Extrai texto de documentos e formulários (OCR) |
| **Personalize** | Recomendações personalizadas |
| **Kendra** | Busca empresarial com IA |

### 4.10 Ferramentas de Desenvolvedor e DevOps

| Serviço | Função |
|---|---|
| **CodeCommit** | Repositório Git gerenciado |
| **CodeBuild** | Compila/testa código |
| **CodeDeploy** | Implanta aplicações |
| **CodePipeline** | CI/CD pipeline completo |
| **CloudFormation** | IaC — template JSON/YAML para provisionar recursos |
| **Cloud Development Kit (CDK)** | IaC usando linguagens de programação (Python, TS) |
| **X-Ray** | Rastreamento e análise de aplicações |
| **Elastic Beanstalk** | Deploy rápido |

### 4.11 Gerenciamento, Monitoramento e Governança

| Serviço | Função |
|---|---|
| **CloudWatch** | Métricas, logs, alarmes, dashboards |
| **CloudTrail** | Logs de API para auditoria |
| **Systems Manager** | Patch, automação, inventário, SSM Session Manager |
| **Config** | Compliance de configuração |
| **Trusted Advisor** | Recomendações de boas práticas |
| **CloudFormation** | Provisionamento IaC |
| **Service Catalog** | Catálogo aprovado de serviços |
| **Organizations + Control Tower** | Governança multi-conta |
| **Well-Architected Tool** | Revisão de arquitetura |

---

## 5. Cobrança, Preço e Suporte (12%)

### 5.1 Modelos de preço AWS

1. **Pay-as-you-go:** pague pelo que usar, sem upfront
2. **Save when you reserve:** reserve capacidade (RI/Savings Plans) para desconto
3. **Save more with volume:** quanto mais você usa, menor o preço por unidade (ex.: S3)

### 5.2 Comparativo de preço EC2

| Modelo | Desconto | Flexibilidade | Uso ideal |
|---|---|---|---|
| **On-Demand** | — | Máxima | Imprevisível |
| **Reserved** | Até 72% | Baixa (padrão), média (convertível) | Previsível, estável |
| **Savings Plans** | Até 72% | Alta (computação geral) | Compromisso de $/h |
| **Spot** | Até 90% | Interrompível | Batch, tolerante a falhas |

### 5.3 Conta e Estrutura

| Conceito | Descrição |
|---|---|
| **Root user** | Conta administrativa principal — proteger com MFA |
| **IAM users** | Usuários da conta |
| **AWS Organizations** | Agrupa contas; **Consolidated Billing** (uma fatura); SCPs |
| **Multi-account strategy** | Isolamento por ambiente/time com cobrança consolidada |
| **Service Quotas** | Limites de serviço por conta (posso solicitar aumento) |

**Consolidated Billing (Organizations):**
- Uma fatura agregada para todas as contas
- **União de descontos** (reserved share, volume discounts) em todas as contas
- Facilita monitoramento central de custos

### 5.4 Ferramentas de Custo

| Ferramenta | Função |
|---|---|
| **AWS Cost Explorer** | Visualiza e analisa gastos (gráficos, filtros) — sem custo adicional |
| **AWS Budgets** | Cria orçamentos e **alarmes** de custo/uso (notificação por email) |
| **Cost and Usage Report (CUR)** | Relatório detalhado (mais completo, para Athena/QuickSight) |
| **AWS Pricing Calculator** | Estima custo de arquitetura antes de implementar |
| **Cost Anomaly Detection** | Detecta gastos anômalos (ML) |
| **Savings Plans / RI recommendations** | Sugestões no Cost Explorer |
| **Billing alarms (CloudWatch)** | Alarmes baseados em métricas de cobrança (S3/CloudWatch) |

### 5.5 Free Tier

- **Sempre gratuito:** 1GB S3 (1 ano), 1 milhão invocações Lambda/mês, CloudWatch 5GB
- **12 meses gratuitos:** EC2 t2.micro/t3.micro (750h/mês), RDS db.t3.micro, EBS 30GB
- **Períodos de teste:** alguns serviços (ex.: 2 meses SageMaker, 3 meses Managed Grafana)

### 5.6 Planos de Suporte (memorize)

| Plano | Custo | Característica principal |
|---|---|---|
| **Basic** | Grátis | Docs, fórum, Trusted Advisor (7 checks) |
| **Developer** | ~$29/mês | Suporte por email (business hours), 1 pessoa |
| **Business** | ~$100/mês | Suporte 24/7, **Trusted Advisor completo**, **Health API**, suporte a casos ilimitados, <1h para impacto |
| **Enterprise On-Ramp** | ~$5.5k/mês | Suporte **Concierge** + TAMs (pools), Well-Architected reviews |
| **Enterprise** | ~$15k/mês | **TAM dedicado (Technical Account Manager)** + **Concierge**, Well-Architected, **15 min** resposta para impacto crítico, **Support Automation Workflows** |

> 💡 **Dica de prova:** se a questão fala de **Technical Account Manager (TAM)** → **Enterprise**; se fala **Concierge** → Enterprise/On-Ramp; se fala **Trusted Advisor completo + 24/7** → Business; se fala **custo/grátis** → Basic.

### 5.7 Marketplace

- **AWS Marketplace:** catálogo de software de terceiros (AMI, SaaS, containers) para implantar rapidamente
- Cobrança consolidada na fatura AWS

---

## 6. Well-Architected Framework

**Seis pilares** (memorize com o acrônimo **C**ost **O**perational **R**eliability **P**erformance **S**ecurity **S**ustainability):

| Pilar | Foco | Exemplos práticos |
|---|---|---|
| **1. Operational Excellence** | Operação e monitoramento | CloudWatch, CloudTrail, IaC, documentação |
| **2. Security** | Proteção de dados e acesso | IAM, MFA, criptografia, WAF, least privilege |
| **3. Reliability** | Recuperação e disponibilidade | Multi-AZ, backups, Auto Scaling, RDS Multi-AZ |
| **4. Performance Efficiency** | Uso eficiente de recursos | Serverless, right-sizing, caching |
| **5. Cost Optimization** | Evitar gasto desnecessário | Spot, right-sizing, Savings Plans, desligar ocioso |
| **6. Sustainability** | Impacto ambiental | Eficiência energética, serverless, direito à escala |

- **Well-Architected Tool:** avalia a arquitetura contra os pilares
- **Design principles:** scale on demand, automation, evolutionary architectures, data-driven decisions, simulate attacks, trade-off decisions

**AWS Cloud Adoption Framework (CAF):**
- Perspectivas: **Business, People, Governance, Platform, Security, Operations**
- Ajuda organizações a planejar a adoção da nuvem (prepare → align → transform)

---

## 7. Modelo de Responsabilidade Compartilhada (detalhe)

**Pergunta clássica da prova:** "Quem é responsável por X?"

| Recurso | AWS | Cliente |
|---|---|---|
| Datacenter físico, hardware, rede física | ✅ | ❌ |
| Manutenção física, refrigeração, energia | ✅ | ❌ |
| Hypervisor | ✅ | ❌ |
| Patches do SO (EC2) | ❌ | ✅ |
| Patches do SO (RDS/Lambda/S3 gerenciado) | ✅ | ❌ |
| Configuração de security groups / NACL | ❌ | ✅ |
| Dados (em repouso/trânsito), acesso e criptografia | ❌ | ✅ |
| Acesso de usuários (IAM, MFA) | ❌ | ✅ |
| Configuração de rede e firewall do cliente | ❌ | ✅ |

---

## 8. Cenários Práticos de Prova

### 8.1 "Qual serviço usar?" — Guia rápido

| Palavra-chave no enunciado | Resposta esperada |
|---|---|
| Banco relacional gerenciado | **RDS** / **Aurora** |
| NoSQL, escala massiva, serverless | **DynamoDB** |
| Analytics/data warehouse | **Redshift** |
| Cache para acelerar | **ElastiCache** |
| CDN, baixa latência global | **CloudFront** |
| DNS, registrar domínio | **Route 53** |
| Servidor virtual com controle | **EC2** |
| Código sem servidor (serverless) | **Lambda** |
| Containers | **ECS / EKS / Fargate** |
| Deploy automático de aplicação (PaaS) | **Elastic Beanstalk** |
| Armazenamento de objetos | **S3** |
| Backup de longo prazo (barato) | **S3 Glacier** |
| Disco de instância | **EBS** |
| Filesystem compartilhado | **EFS** |
| Migrar dados offline (volume gigante) | **Snowball / Snowmobile** |
| Quem fez o quê (auditoria de API) | **CloudTrail** |
| Monitorar métricas/alarmes | **CloudWatch** |
| Detectar ameaças | **GuardDuty** |
| WAF/DDoS | **WAF / Shield** |
| Relatórios de conformidade | **Artifact** |
| Recomendações de boas práticas/custo | **Trusted Advisor** |
| Verificar configuração de recursos | **AWS Config** |
| Custos por serviço/time | **Cost Explorer** |
| Orçamento com alarme | **AWS Budgets** |
| Estimar custo antes de criar | **Pricing Calculator** |
| Mover email grande | **SES** |
| Notificações (pub/sub) | **SNS** |
| Fila desacoplada | **SQS** |
| Conversa com usuário (chatbot) | **Lex** |
| Texto → fala | **Polly** |
| Fala → texto | **Transcribe** |
| Análise de imagem/vídeo | **Rekognition** |
| Tradução | **Translate** |
| Machine Learning completo | **SageMaker** |
| Orquestração de workflows | **Step Functions** |
| Provisionar infra via template | **CloudFormation** |

### 8.2 Erros comuns (não caia nesses)

1. **Confundir CloudTrail com CloudWatch** — CloudTrail = quem fez (auditoria); CloudWatch = como está (métricas)
2. **Confundir Security Group com NACL** — SG é nível instância (stateful); NACL é nível sub-rede (stateless)
3. **Confundir IAM User com Role** — user tem credenciais de longo prazo; role é temporária (assumida)
4. **Achar que Spot é para tudo** — Spot é para cargas tolerantes a interrupção
5. **Achar que RI serve para cargas imprevisíveis** — RI é para carga previsível
6. **Trocar Route 53 por CloudFront** — Route 53 é DNS; CloudFront é CDN
7. **Dizer que a AWS protege os dados do cliente** — o cliente é responsável pelos dados e acesso (exceto camada física)
8. **Confundir Backup (EBS snapshot) com Replicação Multi-AZ** — snapshot = point-in-time; Multi-AZ = alta disponibilidade contínua

### 8.3 Estratégia de prova

1. **Leia a última frase** da questão primeiro (o que está sendo perguntado)
2. Identifique o **objetivo** (custo, segurança, latência, disponibilidade)
3. Elimine respostas que resolvem problema errado
4. Em questões de "múltiplas respostas", marque somente o que a pergunta pede
5. Cuidado com **NEVER / ALWAYS / ONLY** — raramente são a resposta certa
6. Se sobrar tempo, revise as não respondidas

---

## 9. Recursos Oficiais de Estudo

| Recurso | Link |
|---|---|
| **Página do exame CLF-C02** | https://aws.amazon.com/certification/certified-cloud-practitioner/ |
| **Exam Guide (PDF)** | https://d1.awsstatic.com/training-and-certification/docs-cloud-practitioner/AWS-Certified-Cloud-Practitioner_Exam-Guide.pdf |
| **Sample Questions** | https://d1.awsstatic.com/training-and-certification/docs-cloud-practitioner/AWS-Certified-Cloud-Practitioner_Sample-Questions.pdf |
| **AWS Skill Builder** | https://skillbuilder.aws/ (curso oficial CLF-C02 + labs gratuitos) |
| **AWS Ramp-Up Guide (Cloud Practitioner)** | https://d1.awsstatic.com/training-and-certification/ramp-up-guides/Ramp-Up_Guide_CloudPractitioner.pdf |
| **Documentação de Serviços** | https://docs.aws.amazon.com/ |
| **AWS Well-Architected** | https://aws.amazon.com/architecture/well-architected/ |
| **Pricing (calculadora)** | https://calculator.aws/ |
| **Whizlabs / Tutorials Dojo (simulados)** | https://www.tutorialsdojo.com/aws-cloud-practitioner/ |
| **Simulado deste repo** | `index.html` (40 questões) |
| **Apresentação** | `estudo.html` (slides de revisão) |
| **Minhas anotações de prova** | https://github.com/rodolfoov/certificacoes |

---

> **Bons estudos!** A CLF-C02 é a porta de entrada para o ecossistema AWS. Domine a terminologia, o modelo de responsabilidade compartilhada, a infraestrutura global e os modelos de preço — esses 4 tópicos sozinhos cobrem mais da metade da prova.

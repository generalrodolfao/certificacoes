"""Lab AI Services Map — mapeamento servico AWS de IA -> caso de uso.

Revisao educacional (sem boto3) dos servicos gerenciados de IA que caem
na AIF-C01: para cada caso de uso, qual servico escolher. Funciona como
flashcards de revisao do dominio 1.
"""

# Servico -> para que serve (o que cai na prova).
SERVICOS = [
    ("Amazon Bedrock", "Foundation models via API: LLMs, Knowledge Bases, Agentes, Guardrails"),
    ("Amazon Transcribe", "Fala -> texto (transcricao, legendas)"),
    ("Amazon Polly", "Texto -> fala (narracao, voz)"),
    ("Amazon Translate", "Traducao automatica entre idiomas"),
    ("Amazon Comprehend", "NLP: sentimentos, entidades, topicos, deteccao de PII"),
    ("Amazon Rekognition", "Visao computacional: imagens, videos, faces"),
    ("Amazon Lex", "Chatbot de voz/texto (mesmo motor da Alexa)"),
    ("Amazon Textract", "OCR: extrair texto/tabelas/formularios de documentos"),
    ("Amazon Kendra", "Busca empresarial inteligente (semantica)"),
    ("Amazon Personalize", "Recomendacoes personalizadas"),
    ("Amazon Forecast", "Previsao de series temporais (demanda, vendas)"),
    ("Amazon Augmented AI", "Revisao humana de predicoes de ML (humano no loop)"),
    ("Amazon Q", "Assistente generativo da AWS para negocios e devs"),
    ("Amazon QuickSight Q", "BI respondendo perguntas em linguagem natural"),
    ("Amazon SageMaker AI", "Plataforma de ML: treinar, tunar, implantar e monitorar modelos"),
]

# Palavra-chave de cenario -> servico (flashcards).
PALAVRAS = [
    ("Transcrever audio de reunioes", "Transcribe"),
    ("Gerar audio a partir de texto", "Polly"),
    ("Traduzir conteudo para varios idiomas", "Translate"),
    ("Analisar sentimentos em avaliacoes", "Comprehend"),
    ("Detectar faces em fotos", "Rekognition"),
    ("Criar um chatbot de atendimento", "Lex"),
    ("Extrair dados de notas fiscais (PDF)", "Textract"),
    ("Busca em documentos corporativos", "Kendra"),
    ("Recomendar produtos por usuario", "Personalize"),
    ("Prever demanda do proximo mes", "Forecast"),
    ("Chamar um LLM pronto via API", "Bedrock"),
    ("Treinar um modelo proprio", "SageMaker"),
    ("Revisar manualmente predicoes do ML", "Amazon A2I"),
]


def main() -> None:
    print("=" * 72)
    print("MAPEAMENTO SERVICO AWS DE IA -> USO (revisao AIF-C01)".center(72))
    print("=" * 72)

    print("\n[Servicos]")
    for servico, uso in SERVICOS:
        print(f"  - {servico:<22} {uso}")

    print("\n[Flashcards: cenário -> servico]")
    for cenario, resposta in PALAVRAS:
        print(f"  {cenario:<45} -> {resposta}")

    print("\n[Dica de prova]")
    print("  'Chamar FM pronto' -> Bedrock. 'Treinar modelo proprio' -> SageMaker.")
    print("  'Fala para texto' -> Transcribe. 'Texto para fala' -> Polly (nao inverta!).")


if __name__ == "__main__":
    main()

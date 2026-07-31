"""
AI-102 Lab: OCR com Azure AI Vision (Image Analysis 4.0 - Read)
Requisito: pip install azure-ai-vision azure-identity
"""

import os
from azure.core.credentials import AzureKeyCredential
from azure.ai.vision.imageanalysis import ImageAnalysisClient
from azure.ai.vision.imageanalysis.models import VisualFeatures


def extract_text_from_image(image_url: str):
    """
    Extrai texto impresso e manuscrito de uma imagem usando a API Read.
    """
    endpoint = os.getenv("VISION_ENDPOINT")
    key = os.getenv("VISION_KEY")

    if not endpoint or not key:
        raise ValueError("Defina VISION_ENDPOINT e VISION_KEY no ambiente.")

    client = ImageAnalysisClient(
        endpoint=endpoint,
        credential=AzureKeyCredential(key),
    )

    try:
        # Usa a feature READ para OCR
        result = client.analyze_from_url(
            image_url=image_url,
            visual_features=[VisualFeatures.READ],
        )

        if result.read is None:
            print("Nenhum texto encontrado na imagem.")
            return

        # Itera sobre blocos e linhas
        for block in result.read.blocks:
            print(f"--- Bloco (linhas: {len(block.lines)}) ---")
            for line in block.lines:
                print(f"  {line.text}")
                for word in line.words:
                    confidence = word.confidence
                    status = "✓" if confidence > 0.8 else "?"
                    print(f"    [{status}] {word.text} ({confidence:.2%})")

        # Resumo
        total_words = sum(
            len(line.words)
            for block in result.read.blocks
            for line in block.lines
        )
        print(f"\nTotal de palavras detectadas: {total_words}")

    except Exception as e:
        print(f"Erro no OCR: {e}")
        raise


if __name__ == "__main__":
    # Imagem com texto: placa de rua
    url = "https://aka.ms/azai-demo-img-street-sign"
    extract_text_from_image(url)

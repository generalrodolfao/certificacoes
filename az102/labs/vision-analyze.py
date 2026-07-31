"""
AI-102 Lab: Análise de Imagem com Azure AI Vision (Image Analysis 4.0)
Requisito: pip install azure-ai-vision azure-identity
"""

import os
from azure.core.credentials import AzureKeyCredential
from azure.ai.vision.imageanalysis import ImageAnalysisClient
from azure.ai.vision.imageanalysis.models import VisualFeatures


def analyze_image(image_url: str):
    """
    Analisa uma imagem: gera legenda, tags e detecta objetos.
    """
    # Configuração do cliente
    endpoint = os.getenv("VISION_ENDPOINT")
    key = os.getenv("VISION_KEY")

    if not endpoint or not key:
        raise ValueError("Defina VISION_ENDPOINT e VISION_KEY no ambiente.")

    client = ImageAnalysisClient(
        endpoint=endpoint,
        credential=AzureKeyCredential(key),
    )

    try:
        # Chama a análise com as features desejadas
        result = client.analyze_from_url(
            image_url=image_url,
            visual_features=[
                VisualFeatures.CAPTION,
                VisualFeatures.TAGS,
                VisualFeatures.OBJECTS,
                VisualFeatures.PEOPLE,
            ],
        )

        # --- Caption (legenda) ---
        if result.caption is not None:
            print(f"Legenda: {result.caption.text} (confiança: {result.caption.confidence:.2%})")

        # --- Tags ---
        if result.tags is not None:
            print("\nTags:")
            for tag in result.tags:
                print(f"  - {tag.name} ({tag.confidence:.2%})")

        # --- Objetos detectados ---
        if result.objects is not None:
            print("\nObjetos:")
            for obj in result.objects:
                box = obj.bounding_box
                print(f"  - {obj.tags[0].name} "
                      f"em (x={box.x}, y={box.y}, w={box.w}, h={box.h})"
                      f" confiança: {obj.tags[0].confidence:.2%}")

        # --- Pessoas ---
        if result.people is not None:
            print(f"\nPessoas detectadas: {len(result.people)}")
            for i, person in enumerate(result.people):
                box = person.bounding_box
                print(f"  Pessoa {i+1}: (x={box.x}, y={box.y}, w={box.w}, h={box.h}) "
                      f"confiança: {person.confidence:.2%}")

        return result

    except Exception as e:
        print(f"Erro ao analisar imagem: {e}")
        raise


if __name__ == "__main__":
    # Exemplo: imagem pública
    url = "https://aka.ms/azai-demo-img-camera"
    analyze_image(url)

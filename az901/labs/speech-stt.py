"""
Reconhecimento de fala (STT) e síntese de fala (TTS) com Azure Speech.
Necessário: pip install azure-cognitiveservices-speech python-dotenv
"""

import os
from dotenv import load_dotenv
import azure.cognitiveservices.speech as speechsdk

load_dotenv()

# Configuração - obtenha do recurso Speech no Foundry
speech_key = os.getenv("SPEECH_KEY", "my-speech-key")
speech_region = os.getenv("SPEECH_REGION", "eastus")

speech_config = speechsdk.SpeechConfig(subscription=speech_key, region=speech_region)
speech_config.speech_recognition_language = "pt-BR"
speech_config.speech_synthesis_voice_name = "pt-BR-AntonioNeural"

# --- STT: reconhecimento de fala pelo microfone ---
def reconhecer_fala():
    print("Fale algo no microfone...")
    recognizer = speechsdk.SpeechRecognizer(speech_config=speech_config)
    result = recognizer.recognize_once()

    if result.reason == speechsdk.ResultReason.RecognizedSpeech:
        print(f"Texto reconhecido: {result.text}")
        return result.text
    elif result.reason == speechsdk.ResultReason.NoMatch:
        print("Nenhuma fala detectada.")
    elif result.reason == speechsdk.ResultReason.Canceled:
        cancellation = speechsdk.CancellationDetails(result)
        print(f"Cancelado: {cancellation.reason}")
        if cancellation.reason == speechsdk.CancellationReason.Error:
            print(f"Erro: {cancellation.error_details}")
    return None

# --- TTS: síntese de fala para o alto-falante ---
def sintetizar_fala(texto):
    synthesizer = speechsdk.SpeechSynthesizer(speech_config=speech_config)
    result = synthesizer.speak_text_async(texto).get()

    if result.reason == speechsdk.ResultReason.SynthesizingAudioCompleted:
        print("Áudio reproduzido com sucesso.")
    elif result.reason == speechsdk.ResultReason.Canceled:
        cancellation = speechsdk.SpeechSynthesisCancellationDetails(result)
        print(f"Síntese cancelada: {cancellation.reason}")

if __name__ == "__main__":
    texto = reconhecer_fala()
    if texto:
        sintetizar_fala(f"Você disse: {texto}")

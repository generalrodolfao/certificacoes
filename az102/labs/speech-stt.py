"""
AI-102 Lab: Speech-to-Text com Azure AI Speech
Requisito: pip install azure-cognitiveservices-speech
"""

import os
import azure.cognitiveservices.speech as speechsdk


def recognize_from_microphone():
    """
    Reconhece fala do microfone e transcreve em tempo real.
    """
    key = os.getenv("SPEECH_KEY")
    region = os.getenv("SPEECH_REGION")

    if not key or not region:
        raise ValueError("Defina SPEECH_KEY e SPEECH_REGION no ambiente.")

    # Cria a configuração do Speech
    speech_config = speechsdk.SpeechConfig(
        subscription=key,
        region=region,
    )
    # Idioma: português brasileiro
    speech_config.speech_recognition_language = "pt-BR"

    # Cria o recognizer com microfone padrão
    audio_config = speechsdk.audio.AudioConfig(use_default_microphone=True)
    recognizer = speechsdk.SpeechRecognizer(
        speech_config=speech_config,
        audio_config=audio_config,
    )

    print("Fale algo agora (pressione Ctrl+C para encerrar)...")
    print("Ouvindo...")

    try:
        # Reconhecimento contínuo (callback)
        done = False

        def on_recognized(evt):
            """Callback quando uma fala é reconhecida."""
            if evt.result.reason == speechsdk.ResultReason.RecognizedSpeech:
                print(f"Você disse: {evt.result.text}")
            elif evt.result.reason == speechsdk.ResultReason.NoMatch:
                print("Nenhum reconhecimento (pode ser ruído)")

        def on_canceled(evt):
            """Callback quando o reconhecimento é cancelado."""
            nonlocal done
            print(f"Reconhecimento cancelado: {evt.reason}")
            if evt.reason == speechsdk.CancellationReason.Error:
                print(f"Detalhes do erro: {evt.error_details}")
            done = True

        def on_session_stopped(evt):
            """Callback quando a sessão termina."""
            nonlocal done
            print("Sessão encerrada.")
            done = True

        # Conecta os eventos
        recognizer.recognized.connect(on_recognized)
        recognizer.canceled.connect(on_canceled)
        recognizer.session_stopped.connect(on_session_stopped)

        # Inicia o reconhecimento contínuo
        recognizer.start_continuous_recognition()

        while not done:
            import time
            time.sleep(0.1)

        recognizer.stop_continuous_recognition()

    except KeyboardInterrupt:
        print("\nEncerrando...")
        recognizer.stop_continuous_recognition()
    except Exception as e:
        print(f"Erro no reconhecimento de fala: {e}")
        raise


def recognize_from_file(audio_file: str):
    """
    Transcreve um arquivo de áudio (WAV).
    """
    key = os.getenv("SPEECH_KEY")
    region = os.getenv("SPEECH_REGION")

    if not key or not region:
        raise ValueError("Defina SPEECH_KEY e SPEECH_REGION no ambiente.")

    speech_config = speechsdk.SpeechConfig(
        subscription=key,
        region=region,
    )
    speech_config.speech_recognition_language = "pt-BR"

    # Usa arquivo como entrada
    audio_config = speechsdk.audio.AudioConfig(filename=audio_file)
    recognizer = speechsdk.SpeechRecognizer(
        speech_config=speech_config,
        audio_config=audio_config,
    )

    print(f"Transcrevendo arquivo: {audio_file}")

    try:
        result = recognizer.recognize_once()

        if result.reason == speechsdk.ResultReason.RecognizedSpeech:
            print(f"Texto: {result.text}")
            return result.text
        elif result.reason == speechsdk.ResultReason.NoMatch:
            print("Nenhuma fala detectada no arquivo.")
        elif result.reason == speechsdk.ResultReason.Canceled:
            cancellation = speechsdk.CancellationDetails(result)
            print(f"Cancelado: {cancellation.reason}")
            if cancellation.reason == speechsdk.CancellationReason.Error:
                print(f"Erro: {cancellation.error_details}")

    except Exception as e:
        print(f"Erro na transcrição: {e}")
        raise


if __name__ == "__main__":
    # Descomente a opção desejada:
    recognize_from_microphone()
    # recognize_from_file("caminho/para/audio.wav")

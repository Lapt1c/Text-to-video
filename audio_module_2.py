import azure.cognitiveservices.speech as speechsdk
import os
from dotenv import load_dotenv

load_dotenv()

AZURE_SPEECH_KEY = os.getenv("AZURE_SPEECH_KEY")
AZURE_REGION = os.getenv("AZURE_REGION")


def genereaza_audio_azure(text, cale_iesire):
    speech_config = speechsdk.SpeechConfig(subscription=AZURE_SPEECH_KEY, region=AZURE_REGION)
    speech_config.set_speech_synthesis_output_format(speechsdk.SpeechSynthesisOutputFormat.Audio16Khz32KBitRateMonoMp3)
    speech_config.speech_synthesis_voice_name = 'ro-RO-AlinaNeural'

    audio_config = speechsdk.audio.AudioOutputConfig(filename=cale_iesire)
    synthesizer = speechsdk.SpeechSynthesizer(speech_config=speech_config, audio_config=audio_config)

    result = synthesizer.speak_text_async(text).get()

    if result.reason == speechsdk.ResultReason.SynthesizingAudioCompleted:
        durata = float(result.audio_duration.total_seconds())
        return durata
    else:
        print(f"Eroare Azure: {result.reason}")
        return 5.0


def genereaza_audio_scene(structura_json):
    os.makedirs("assets/audio", exist_ok=True)

    for scena in structura_json["scenes"]:
        text = scena["script"]

        # AICI ERA PROBLEMA - Am corectat cheia pentru a se potrivi cu NLP-ul
        nr_scena = scena.get("scene_number", scena.get("scena", 1))

        cale_fisier = f"assets/audio/scene_{nr_scena}.mp3"

        print(f"  > Generare voce Azure pentru scena {nr_scena}...")
        durata = genereaza_audio_azure(text, cale_fisier)

        scena["audio_path"] = cale_fisier
        scena["duration"] = durata

    return structura_json
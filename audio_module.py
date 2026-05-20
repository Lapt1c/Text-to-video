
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
        # Calculam durata automata din metadatele Azure
        durata = result.audio_duration.total_seconds()
        return durata
    else:
        print(f"Eroare Azure: {result.reason}")
        return 0


def genereaza_audio_scene(structura_json):
    """Functia pe care o apeleaza main_pipeline.py"""
    os.makedirs("assets/audio", exist_ok=True)

    for scena in structura_json["scenes"]:
        text = scena["script"]
        cale_fisier = f"assets/audio/scene_{scena['scena']}.mp3"

        print(f"Generare voce Azure pentru scena {scena['scena']}...")
        durata = genereaza_audio_azure(text, cale_fisier)

        scena["audio_path"] = cale_fisier
        scena["duration"] = durata

    return structura_json


if __name__ == "__main__":
    date_test = {
        "titlu": "Test Azure Neural Voice",
        "scenes": [
            {
                "scena": 1,
                "script": "Salut! Aceasta este Alina, vocea neurală de la Microsoft Azure. Sun mult mai natural, nu-i așa?"
            },
            {
                "scena": 2,
                "script": "Acum verificăm dacă durata este calculata corect pentru sincronizarea video."
            }
        ]
    }

    print("=== TESTARE VOCE AZURE START ===")
    rezultat = genereaza_audio_scene(date_test)

    import json

    print("\nRezultat Final JSON:")
    print(json.dumps(rezultat, indent=4))
    print("\n=== TESTARE FINALIZATA ===")
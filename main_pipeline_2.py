"""
main_pipeline.py - Orchestratorul Principal al Proiectului
=========================================================
Leaga toate modulele echipei:
  Persoana 1 (nlp_module_2.py) -> text => JSON cu scene
  Persoana 2 (audio_module_2.py) -> script => fisiere .mp3 + durate
  Persoana 3 (engine.py)       -> scene + audio => video .mp4

Ruleaza cu: python main_pipeline.py
"""

import os
import sys
import json
import time

from audio_module_2 import genereaza_audio_scene
from engine import genereaza_video_final
from nlp_module_cloud import proceseaza_text

# CONFIGURARE
CONFIG = {
    "background_path": "assets/background.png",
    "music_path": "assets/background_music.mp3",
    "output_path": "output_video_final.mp4",
}

import datetime


def genereaza_fisier_srt(structura_scene, cale_iesire="output_subtitrari.srt"):
    """Transforma duratele scenelor intr-un fisier de subtitrari SRT oficial."""
    with open(cale_iesire, "w", encoding="utf-8") as f:
        timp_curent = 0.0
        for index, scena in enumerate(structura_scene["scenes"]):
            # Calculam timpul de start si de final pentru subtitrare
            start_td = datetime.timedelta(seconds=timp_curent)
            end_td = datetime.timedelta(seconds=timp_curent + scena["duration"])

            # Formatam timpii pentru standardul SRT (00:00:00,000)
            start_str = "0" + str(start_td)[:-3].replace('.', ',') if '.' in str(start_td) else "0" + str(
                start_td) + ",000"
            end_str = "0" + str(end_td)[:-3].replace('.', ',') if '.' in str(end_td) else "0" + str(end_td) + ",000"

            f.write(f"{index + 1}\n")
            f.write(f"{start_str} --> {end_str}\n")
            f.write(f"{scena.get('on_screen_text', scena.get('script', ''))}\n\n")

            timp_curent += scena["duration"]
    print(f"  ✓ Fișier SRT generat cu succes la: {cale_iesire}")


def ruleaza_pipeline(text_input: str) -> str:
    print("\n" + "=" * 60)
    print("  AI VIDEO ANIMATION TOOL - PIPELINE START")
    print("=" * 60)

    # --- INJECȚIA SECRETĂ PENTRU A OPRI INSTRUCȚIUNILE ---
    regula_stricta = (
        " \n\nIMPORTANT: Scrie STRICT textul pe care îl va citi naratorul (voiceover-ul) direct către public. "
        "NU folosi cuvinte precum 'Începeți cu', 'Explicați', 'Mutați la', 'Descrieți'. "
        "Scrie o poveste fluentă și captivantă, la persoana a 3-a sau a 1-a."
    )
    text_input_modificat = text_input + regula_stricta

    #  ETAPA 1: NLP - Segmentare text in scene
    print("\n[ETAPA 1] Procesare NLP - segmentare text...")

    # Trimitem textul modificat, nu pe cel brut
    script_text_brut = proceseaza_text(text_input_modificat)

    # TRANSFORMAREA MAGICA DIN TEXT IN DICTIONAR
    try:
        structura_scene = json.loads(script_text_brut)
    except json.JSONDecodeError:
        print("\n Eroare NLP: Inteligenta artificiala nu a generat un JSON valid. Iata ce a generat:")
        print(script_text_brut)
        raise Exception("Eroare la parsarea JSON-ului generat de NLP.")

    print(f"  ✓ {len(structura_scene['scenes'])} scene generate")

    #  ETAPA 2: Audio - Generare TTS pentru fiecare scena
    print("\n[ETAPA 2] Generare audio TTS (Azure Alina)...")

    # Modulul audio citeste JSON-ul, face mp3-urile si scrie duratele in acelasi JSON
    structura_scene = genereaza_audio_scene(structura_scene)

    print(f"  ✓ Audio generat pentru {len(structura_scene['scenes'])} scene")

    #  ETAPA 3: Video - Asamblare finala
    print("\n[ETAPA 3] Generare video final...")

    lista_scene_engine = []
    for scena in structura_scene["scenes"]:
        # Cautam iconita corespunzatoare
        icon_path = _rezolva_iconita(scena.get("keyword", "generic"))

        lista_scene_engine.append({
            "text": scena.get("on_screen_text", scena.get("script", "")),
            "icon": icon_path,
            "audio": scena.get("audio_path", ""),
        })

    # Apelam motorul tau video (Persoana 3). Acesta va salva fisierul și va returna calea.
    cale_video_final = genereaza_video_final(
        lista_scene=lista_scene_engine,
        background_path=CONFIG["background_path"],
        music_path=CONFIG["music_path"]
    )

    # --- MAGIA PENTRU A NU SUPRASCRIE VIDEO-UL ---
    timestamp = time.strftime("%Y%m%d_%H%M%S")

    # Creăm un nume complet unic
    cale_video_unic = cale_video_final.replace(".mp4", f"_{timestamp}.mp4")

    # Redenumim fișierul vechi cu numele nou unic
    os.rename(cale_video_final, cale_video_unic)


    # --- APELAREA FUNCTIEI SRT ---
    cale_srt = cale_video_unic.replace(".mp4", ".srt")
    genereaza_fisier_srt(structura_scene, cale_srt)

    print("\n" + "=" * 60)
    print(f"  ✓ PIPELINE COMPLET! Video salvat ca: {cale_video_unic}")
    print("=" * 60 + "\n")

    return cale_video_unic, structura_scene

def _rezolva_iconita(keyword: str) -> str:
    # Ignoram diacriticele sau majusculele puse de AI din greseala
    keyword_curat = keyword.lower().strip()
    cale = f"assets/icons/{keyword_curat}.png"
    if os.path.exists(cale):
        return cale
    return "assets/test_icon.png"  # Folosim iconita ta de test daca nu gaseste cuvantul


if __name__ == "__main__":
    text_demo = "Satelitii artificiali ai Pamantului. Istorie si orbita."

    try:
        video_path, scene = ruleaza_pipeline(text_demo)
        print(f"Video disponibil la: {video_path}")
    except Exception as e:
        print(f"\n Eroare pipeline: {e}")
        sys.exit(1)
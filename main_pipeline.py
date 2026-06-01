

"""
main_pipeline.py - Orchestratorul Principal al Proiectului
=========================================================
Leaga toate modulele echipei:
  Persoana 1 (nlp_module.py)   -> text => JSON cu scene
  Persoana 2 (audio_module.py) -> script => fisiere .mp3 + durate
  Persoana 3 (engine.py)       -> scene + audio => video .mp4

Ruleaza cu: python main_pipeline.py
"""
import os
import sys

from audio_module import genereaza_audio_scene  # Persoana 2 (ACUM ACTIVAT)
from engine import genereaza_video_final  # Persoana 3 (noi)
from nlp_module_2 import proceseaza_text  # Persoana 1

# IMPORTURI DIN MODULELE ECHIPEI
# (Scoaterea de sub comentariu a modulelor pe masura ce sunt gata)

# CONFIGURARE
CONFIG = {
    "background_path": "assets/backgrounds/background_blue.png",
    "music_path": "assets/audio/background_music.mp3",
    "output_path": "output/video_final.mp4",
    "volum_muzica": 0.08,
}


# FUNCTIE PRINCIPALA
def ruleaza_pipeline(text_input: str) -> str:
    """
    Pipeline complet: text -> video .mp4

    Etape:
    1. NLP (Persoana 1): text => structura JSON cu scene
    2. Audio (Persoana 2): script fiecare scena => .mp3 + durata
    3. Video (Persoana 3): scene + audio => .mp4 final
    """

    print("\n" + "=" * 60)
    print("  AI VIDEO ANIMATION TOOL - PIPELINE START")
    print("=" * 60)

    #  ETAPA 1: NLP - Segmentare text in scene
    print("\n[ETAPA 1] Procesare NLP - segmentare text...")

    # Placeholder pana Persoana 1 termina nlp_module.py
    #structura_scene = _placeholder_nlp(text_input)
    structura_scene = proceseaza_text(text_input)

    print(f"  ✓ {len(structura_scene['scenes'])} scene generate")

    #  ETAPA 2: Audio - Generare TTS pentru fiecare scena
    print("\n[ETAPA 2] Generare audio TTS (Azure Alina)...")

    # AICI FOLOSIM MODULUL TAU REAL IN LOC DE PLACEHOLDER
    structura_scene = genereaza_audio_scene(structura_scene)

    print(f"  ✓ Audio generat pentru {len(structura_scene['scenes'])} scene")

    #  ETAPA 3: Video - Asamblare finala
    print("\n[ETAPA 3] Generare video final...")

    # Convertim structura JSON in formatul asteptat de engine.py
    lista_scene_engine = []
    for scena in structura_scene["scenes"]:
        # Rezolvam keyword-ul pentru iconita
        icon_path = _rezolva_iconita(scena.get("keyword", "generic"))

        lista_scene_engine.append({
            "text": scena.get("on_screen_text", scena.get("script", "")),
            "icon": icon_path,
            "audio": scena.get("audio_path", ""),
        })

    # Apelam motorul video (Persoana 3)
    output_path = genereaza_video_final(
        lista_scene=lista_scene_engine,
        background_path=CONFIG["background_path"],
        output_path=CONFIG["output_path"],
        music_path=CONFIG["music_path"],
        volum_muzica=CONFIG["volum_muzica"],
    )

    print("\n" + "=" * 60)
    print(f"  ✓ PIPELINE COMPLET! Video: {output_path}")
    print("=" * 60 + "\n")

    return output_path


# PLACEHOLDER-URI (vor fi inlocuite cu modulele reale)

def _placeholder_nlp(text: str) -> dict:
    """
    TEMPORAR: Returneaza un JSON de test.
    Am adaptat cheile (scena) sa se potriveasca cu modulul audio Azure.
    """
    print("  [!] Folosind placeholder NLP (Persoana 1 nu a terminat inca)")
    return {
        "titlu": "Prezentare Produs Demo",
        "scenes": [
            {
                "scena": 1,
                "script": "Bun venit la prezentarea noastra. Acesta este primul test cu vocea Azure.",
                "on_screen_text": "Bun Venit!",
                "keyword": "welcome"
            },
            {
                "scena": 2,
                "script": "Produsul nostru rezolva probleme complexe rapid si eficient.",
                "on_screen_text": "Solutia Noastra",
                "keyword": "solution"
            },
            {
                "scena": 3,
                "script": "Va multumim pentru atentie si va dorim o zi superba!",
                "on_screen_text": "Multumim!",
                "keyword": "thanks"
            }
        ]
    }


def _rezolva_iconita(keyword: str) -> str:
    """
    Cauta iconita pentru keyword. Daca nu exista, returneaza generica.
    """
    cale = f"assets/icons/{keyword}.png"
    if os.path.exists(cale):
        return cale
    return "assets/icons/generic.png"


# ENTRY POINT
if __name__ == "__main__":
    text_demo = """
    Aplicatia noastra revolutioneaza modul in care echipele de produs comunica ideile.
    Prin inteligenta artificiala, transformam descrieri text in videoclipuri animate.
    """

    try:
        video_path = ruleaza_pipeline(text_demo)
        print(f"Video disponibil la: {video_path}")
    except Exception as e:
        print(f"\n Eroare pipeline: {e}")
        sys.exit(1)


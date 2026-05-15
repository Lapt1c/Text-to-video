import os
from gtts import gTTS
from mutagen.mp3 import MP3


def genereaza_audio_scene(structura_scene):
    """
    Primeste structura generata de LLM, creeaza fisierele audio pentru fiecare scena,
    si adauga calea fisierului si durata exacta inapoi in dictionar.
    """
    # Cream folderul de destinatie daca nu exista (assets/audio)
    audio_folder = os.path.join("assets", "audio")
    os.makedirs(audio_folder, exist_ok=True)

    print("=== START MODUL AUDIO ===")

    # Parcurgem lista de scene din dictionar
    for scena in structura_scene.get("scenes", []):
        # Extragem datele din scena (presupunem cheile 'scena' pt numar si 'script' pt text)
        numar_scena = scena.get("scena", 0)
        script_text = scena.get("script", "")

        if not script_text:
            print(f"Avertisment: Scena {numar_scena} nu are script!")
            continue

        # TASK 2: Calea unde vom salva fisierul mp3
        cale_mp3 = os.path.join(audio_folder, f"scene_{numar_scena}.mp3")

        # TASK 1 & 2: Generare audio folosind gTTS (Google Text-to-Speech)
        print(f"Generez audio pentru scena {numar_scena}...")
        tts = gTTS(text=script_text, lang='ro')  # 'ro' pentru limba romana
        tts.save(cale_mp3)

        # TASK 3: Citirea duratei exacte a fisierului proaspat salvat
        audio_info = MP3(cale_mp3)
        durata = audio_info.info.length

        # Actualizam dictionarul cu noile informatii
        scena["audio_path"] = cale_mp3
        scena["duration"] = round(durata, 3)  # Rotunjim la 3 zecimale (ex: 4.273)

        print(f"[+] Salvat: {cale_mp3} | Durata: {scena['duration']} secunde")

    print("=== MODUL AUDIO FINALIZAT ===")

    # Returnam dictionarul actualizat catre fluxul principal (pipeline)
    return structura_scene


# ==========================================
# TESTARE MODUL (Se executa doar daca rulezi direct acest fisier)
# ==========================================
if __name__ == "__main__":
    # Acesta este un mock-up (exemplu de date) exact cum iti va trimite Persoana 1
    mock_data_de_la_persoana_1 = {
        "titlu": "Prezentare Test",
        "scenes": [
            {
                "scena": 1,
                "script": "Salut! Bine ai venit la prezentarea noului nostru proiect de inteligenta artificiala.",
                "cuvinte_cheie": ["salut", "proiect"]
            },
            {
                "scena": 2,
                "script": "Acesta este un test pentru a verifica daca modulul audio functioneaza corect si sincronizeaza timpii.",
                "cuvinte_cheie": ["test", "audio", "timp"]
            }
        ]
    }

    # Rulam functia
    rezultat_final = genereaza_audio_scene(mock_data_de_la_persoana_1)

    # Afisam rezultatul ca sa vedem daca au fost adaugate 'audio_path' si 'duration'
    import json

    print("\nRezultat Output Dictionar:")
    print(json.dumps(rezultat_final, indent=4))
"""
setup_assets.py - Script de initializare proiect
Ruleaza O SINGURA DATA pentru a crea structura de foldere si asset-urile de test.
Util pentru toti membrii echipei cand cloneaza repo-ul.

Rulare: python setup_assets.py
"""

import os
import struct
import wave
import array
import math
from PIL import Image, ImageDraw


def creeaza_structura_foldere():
    """Creeaza toate folderele necesare proiectului."""
    foldere = [
        "assets/backgrounds",
        "assets/icons",
        "assets/audio",
        "assets/fonts",
        "assets/temp",
        "output",
    ]
    for folder in foldere:
        os.makedirs(folder, exist_ok=True)
        print(f"  ✓ {folder}/")


def genereaza_fundal_test(cale: str = "assets/backgrounds/background_blue.png"):
    """Genereaza un fundal gradient albastru-corporate pentru teste."""
    latime, inaltime = 1920, 1080
    img = Image.new("RGB", (latime, inaltime))
    draw = ImageDraw.Draw(img)

    # Gradient vertical albastru inchis -> albastru mediu
    for y in range(inaltime):
        factor = y / inaltime
        r = int(10 + factor * 20)
        g = int(25 + factor * 50)
        b = int(80 + factor * 60)
        draw.line([(0, y), (latime, y)], fill=(r, g, b))

    # Linie decorativa subtire
    draw.rectangle([(0, inaltime - 8), (latime, inaltime)], fill=(0, 180, 255))

    img.save(cale)
    print(f"  ✓ Fundal generat: {cale}")


def genereaza_iconita_generica(cale: str = "assets/icons/generic.png"):
    """Genereaza o iconita placeholder (cerc alb pe transparent)."""
    size = 512
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Cerc principal
    margin = 30
    draw.ellipse(
        [(margin, margin), (size - margin, size - margin)],
        fill=(255, 255, 255, 200),
        outline=(200, 220, 255, 255),
        width=8
    )

    # Simbol simplu (stea schematica)
    cx, cy, r = size // 2, size // 2, size // 4
    draw.ellipse([(cx - r, cy - r), (cx + r, cy + r)], fill=(100, 160, 255, 230))

    img.save(cale)
    print(f"  ✓ Iconita generica: {cale}")


def _genereaza_ton_wav(cale_wav: str, frecventa: float = 440.0, durata: float = 3.0, volum: float = 0.3):
    """Genereaza un fisier WAV cu un ton pur (pentru teste fara API TTS)."""
    sample_rate = 44100
    n_samples = int(sample_rate * durata)

    samples = array.array("h")
    for i in range(n_samples):
        val = int(volum * 32767 * math.sin(2 * math.pi * frecventa * i / sample_rate))
        samples.append(val)

    with wave.open(cale_wav, "w") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(sample_rate)
        f.writeframes(samples.tobytes())


def genereaza_audio_test():
    """Genereaza fisiere audio placeholder pentru testare locala."""
    audio_files = [
        ("assets/audio/test_s1.mp3", 440.0, 3.5),
        ("assets/audio/test_s2.mp3", 523.0, 4.0),
        ("assets/audio/test_s3.mp3", 392.0, 3.0),
    ]

    for cale_mp3, freq, dur in audio_files:
        cale_wav = cale_mp3.replace(".mp3", ".wav")
        _genereaza_ton_wav(cale_wav, frecventa=freq, durata=dur)

        # Redenumeste ca .mp3 (MoviePy accepta WAV; pentru .mp3 real, Persoana 2 va folosi API TTS)
        os.rename(cale_wav, cale_mp3)
        print(f"  ✓ Audio placeholder: {cale_mp3} ({dur}s)")

    # Muzica de fundal (ton foarte jos)
    cale_muzica_wav = "assets/audio/background_music.wav"
    _genereaza_ton_wav(cale_muzica_wav, frecventa=80.0, durata=30.0, volum=0.05)
    os.rename(cale_muzica_wav, "assets/audio/background_music.mp3")
    print("  ✓ Muzica fundal placeholder: assets/audio/background_music.mp3")


def main():
    print("\n" + "=" * 50)
    print("  SETUP PROIECT: AI Video Animation Tool")
    print("=" * 50 + "\n")

    print("[1/4] Creare structura foldere...")
    creeaza_structura_foldere()

    print("\n[2/4] Generare fundal test...")
    genereaza_fundal_test()

    print("\n[3/4] Generare iconita generica...")
    genereaza_iconita_generica()

    print("\n[4/4] Generare audio placeholder (fara API TTS)...")
    genereaza_audio_test()

    print("\n" + "=" * 50)
    print("  ✓ Setup complet! Poti rula acum:")
    print("    python engine.py     (test video engine)")
    print("    streamlit run app.py (interfata web)")
    print("=" * 50 + "\n")


if __name__ == "__main__":
    main()

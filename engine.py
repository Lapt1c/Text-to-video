"""
engine.py - Video Engine (Persoana 3: Responsabil Video)
Responsabilitate: Asambleaza scene (imagine + iconita + text + audio) intr-un .mp4 final.
"""

from moviepy import ImageClip, AudioFileClip, CompositeVideoClip, CompositeAudioClip, concatenate_videoclips
from moviepy.video.fx import Resize, CrossFadeIn
from moviepy.audio.fx import MultiplyVolume
from PIL import Image, ImageDraw, ImageFont
import os
import sys


# CONSTANTE GLOBALE

LATIME_VIDEO = 1920
INALTIME_VIDEO = 1080
FPS = 24
DURATA_FADE = 0.5  # secunde crossfade intre scene

# Fonturi fallback (in ordine de prioritate)
FONTURI_POSIBILE = [
    "assets/fonts/Montserrat-Bold.ttf",  # font custom din proiect
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",  # Linux
    "/System/Library/Fonts/Helvetica.ttc",  # macOS
    "C:/Windows/Fonts/arial.ttf",  # Windows
]


def _get_font(marime: int = 55):
    """Incearca sa incarce un font valid; fallback la fontul default PIL."""
    for cale in FONTURI_POSIBILE:
        if os.path.exists(cale):
            try:
                return ImageFont.truetype(cale, marime)
            except IOError:
                continue
    print("[AVERTISMENT] Nu s-a gasit niciun font TTF. Se foloseste fontul default (mic).")
    return ImageFont.load_default()



# GENERARE IMAGINE TEXT (overlay transparent)

def creeaza_imagine_text(
    text: str,
    latime: int = LATIME_VIDEO,
    inaltime: int = 220,
    marime_font: int = 60,
    cale_output: str = "assets/temp/temp_text.png"
) -> str:
    """
    Genereaza o imagine PNG transparenta cu textul centrat si umbra.
    Returneaza calea catre fisierul generat.
    """
    os.makedirs(os.path.dirname(cale_output), exist_ok=True)

    img = Image.new("RGBA", (latime, inaltime), (255, 255, 255, 0))
    draw = ImageDraw.Draw(img)
    font = _get_font(marime_font)

    # Calculeaza pozitia centrata
    text_box = draw.textbbox((0, 0), text, font=font)
    text_w = text_box[2] - text_box[0]
    text_h = text_box[3] - text_box[1]
    x = (latime - text_w) // 2
    y = (inaltime - text_h) // 2

    # Umbra (offset 3px)
    draw.text((x + 3, y + 3), text, font=font, fill=(0, 0, 0, 180))
    # Text principal alb
    draw.text((x, y), text, font=font, fill=(255, 255, 255, 255))

    img.save(cale_output)
    return cale_output



# CREARE SCENA INDIVIDUALA

def creeaza_scena(
    text_ecran: str,
    icon_path: str,
    audio_path: str,
    background_path: str,
    pozitie_text_y: int = 870,
    latime_iconita: int = 280
) -> CompositeVideoClip:
    """
    Construieste un clip video pentru o singura scena:
      - Fundal (imagine sau video in bucla)
      - Iconita centrata
      - Text overlay jos
      - Audio sincronizat

    Args:
        text_ecran:      Textul afisat pe ecran (on_screen_text din JSON)
        icon_path:       Calea catre iconita .png
        audio_path:      Calea catre fisierul audio .mp3
        background_path: Calea catre imaginea de fundal
        pozitie_text_y:  Pozitia verticala a textului (pixeli de sus)
        latime_iconita:  Latimea la care se redimensioneaza iconita

    Returns:
        CompositeVideoClip cu audio atasat
    """
    if not os.path.exists(audio_path):
        raise FileNotFoundError(f"Fisierul audio nu a fost gasit: {audio_path}")
    if not os.path.exists(background_path):
        raise FileNotFoundError(f"Fundalul nu a fost gasit: {background_path}")
    if not os.path.exists(icon_path):
        print(f"[AVERTISMENT] Iconita '{icon_path}' lipseste. Se foloseste iconita generica.")
        icon_path = "assets/icons/generic.png"

    audio = AudioFileClip(audio_path)
    durata = audio.duration

    # 1. Fundal
    fundal = (ImageClip(background_path)
              .with_duration(durata)
              .resized((LATIME_VIDEO, INALTIME_VIDEO)))

    # 2. Iconita centrata vertical (usor deasupra centrului)
    iconita = (ImageClip(icon_path)
               .with_duration(durata)
               .with_effects([Resize(width=latime_iconita)])
               .with_position("center"))

    # 3. Text overlay
    cale_text_img = creeaza_imagine_text(
        text=text_ecran,
        latime=LATIME_VIDEO,
        cale_output=f"assets/temp/text_{hash(text_ecran) % 99999}.png"
    )
    clip_text = (ImageClip(cale_text_img)
                 .with_duration(durata)
                 .with_position(("center", pozitie_text_y)))

    # 4. Compozitie
    scena = CompositeVideoClip(
        [fundal, iconita, clip_text],
        size=(LATIME_VIDEO, INALTIME_VIDEO)
    ).with_audio(audio)

    return scena


# GENERARE VIDEO FINAL

def genereaza_video_final(
    lista_scene: list[dict],
    background_path: str,
    output_path: str = "output/video_final.mp4",
    music_path: str = None,
    volum_muzica: float = 0.08
) -> str:
    """
    Asambleaza toate scenele intr-un singur video cu fade intre ele.

    Args:
        lista_scene:    Lista de dict-uri cu cheile: text, icon, audio
                        (poate primi direct scenele din JSON-ul de la Persoana 1)
        background_path: Calea catre imaginea de fundal comuna
        output_path:    Unde se salveaza .mp4 final
        music_path:     (Optional) Muzica de fundal
        volum_muzica:   Volumul muzicii de fundal (0.0 - 1.0)

    Returns:
        Calea catre fisierul video generat
    """
    if not lista_scene:
        raise ValueError("Lista de scene este goala!")

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    os.makedirs("assets/temp", exist_ok=True)

    print(f"[ENGINE] Se proceseaza {len(lista_scene)} scene...")

    # ── Construieste fiecare scena ──
    clipuri = []
    for i, scena in enumerate(lista_scene):
        print(f"  [Scene {i+1}/{len(lista_scene)}] '{scena.get('text', scena.get('on_screen_text', ''))[:40]}...'")

        # Compatibil cu ambele formate (dict simplu sau JSON complet de la Persoana 1)
        text = scena.get("text") or scena.get("on_screen_text", "")
        icon = scena.get("icon") or scena.get("icon_path", "assets/icons/generic.png")
        audio = scena.get("audio") or scena.get("audio_path", "")

        clip = creeaza_scena(
            text_ecran=text,
            icon_path=icon,
            audio_path=audio,
            background_path=background_path
        )
        clipuri.append(clip)

    # ── Concateneaza cu crossfade ──
    # FIX: concatenate_videoclips cu padding negativ pentru overlap fade
    if len(clipuri) == 1:
        video_final = clipuri[0]
    else:
        # Adauga efect CrossFadeIn pe toate scenele (mai putin prima)
        clipuri_cu_fade = [clipuri[0]]
        for clip in clipuri[1:]:
            clipuri_cu_fade.append(clip.with_effects([CrossFadeIn(DURATA_FADE)]))

        video_final = concatenate_videoclips(
            clipuri_cu_fade,
            padding=-DURATA_FADE,  # overlap pentru crossfade
            method="compose"
        )

    # ── Muzica de fundal (optional) ──
    if music_path and os.path.exists(music_path):
        print(f"[ENGINE] Se adauga muzica de fundal: {music_path}")
        muzica = (AudioFileClip(music_path)
                  .with_duration(video_final.duration)
                  .with_effects([MultiplyVolume(volum_muzica)]))

        audio_final = CompositeAudioClip([video_final.audio, muzica])
        video_final = video_final.with_audio(audio_final)
    else:
        if music_path:
            print(f"[AVERTISMENT] Muzica nu a fost gasita: {music_path}")

    # ── Export ──
    print(f"[ENGINE] Se exporta video: {output_path}")
    video_final.write_videofile(
        output_path,
        fps=FPS,
        codec="libx264",
        audio_codec="aac",
        temp_audiofile="assets/temp/temp_audio.m4a",
        remove_temp=True,
        logger="bar"
    )

    print(f"[ENGINE] ✓ Video generat cu succes: {output_path}")
    return output_path



# TEST LOCAL

if __name__ == "__main__":
    print("=== TEST ENGINE ===")
    print("Verifica ca exista fisierele de test in assets/ inainte de a rula.")

    date_test = [
        {
            "text": "Bine ati venit la prezentarea produsului",
            "icon": "assets/icons/generic.png",
            "audio": "assets/audio/test_s1.mp3"
        },
        {
            "text": "Acesta este un sistem inteligent automat",
            "icon": "assets/icons/generic.png",
            "audio": "assets/audio/test_s2.mp3"
        },
        {
            "text": "Va multumim pentru atentie!",
            "icon": "assets/icons/generic.png",
            "audio": "assets/audio/test_s3.mp3"
        }
    ]

    try:
        output = genereaza_video_final(
            lista_scene=date_test,
            background_path="assets/backgrounds/background_blue.png",
            output_path="output/test_video.mp4",
            music_path="assets/audio/background_music.mp3"
        )
        print(f"\n✓ Test reusit! Video salvat la: {output}")
    except FileNotFoundError as e:
        print(f"\n✗ Eroare: {e}")
        print("Ruleaza mai intai: python setup_assets.py")
        sys.exit(1)

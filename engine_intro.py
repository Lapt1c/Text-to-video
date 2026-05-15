from moviepy import ImageClip, AudioFileClip, CompositeVideoClip, CompositeAudioClip
from moviepy.video.fx import Resize, CrossFadeIn
from moviepy.audio.fx import MultiplyVolume
from PIL import Image, ImageDraw, ImageFont
import os


def creeaza_imagine_text(text, latime=1920, inaltime=200):
    img = Image.new('RGBA', (latime, inaltime), (255, 255, 255, 0))
    draw = ImageDraw.Draw(img)

    try:
        font = ImageFont.truetype("arial.ttf", 55)
    except IOError:
        font = ImageFont.load_default()

    text_box = draw.textbbox((0, 0), text, font=font)
    text_w = text_box[2] - text_box[0]
    text_h = text_box[3] - text_box[1]

    x = (latime - text_w) // 2
    y = (inaltime - text_h) // 2

    draw.text((x + 2, y + 2), text, font=font, fill=(0, 0, 0, 255))
    draw.text((x, y), text, font=font, fill=(255, 255, 255, 255))

    cale_text = "assets/temp_text.png"
    img.save(cale_text)
    return cale_text


def creeaza_scena(text_ecran, icon_path, audio_path, background_path):
    audio = AudioFileClip(audio_path)
    durata = audio.duration

    fundal = ImageClip(background_path).with_duration(durata)

    iconita = (ImageClip(icon_path)
               .with_duration(durata)
               .with_position(('center', 'center'))
               .with_effects([Resize(width=250)]))

    cale_img_text = creeaza_imagine_text(text_ecran)
    clip_text = (ImageClip(cale_img_text)
                 .with_duration(durata)
                 .with_position(('center', 800)))

    scena_finala = CompositeVideoClip([fundal, iconita, clip_text]).with_audio(audio)
    return scena_finala


def genereaza_video_final(lista_scene, background_path, music_path=None):
    clipuri_scene = []
    timp_curent = 0.0

    for scena in lista_scene:
        clip_scena = creeaza_scena(
            text_ecran=scena["text"],
            icon_path=scena["icon"],
            audio_path=scena["audio"],
            background_path=background_path
        )
        # Corectat in v2.0: crossfadein se aplica acum ca efect
        clip_scena = clip_scena.with_start(timp_curent).with_effects([CrossFadeIn(0.5)])
        clipuri_scene.append(clip_scena)
        timp_curent += clip_scena.duration

    video_fara_muzica = CompositeVideoClip(clipuri_scene)

    if music_path and os.path.exists(music_path):
        muzica = AudioFileClip(music_path).with_duration(video_fara_muzica.duration)
        muzica = muzica.with_effects([MultiplyVolume(0.1)])

        audio_combinat = CompositeAudioClip([video_fara_muzica.audio, muzica])
        video_final = video_fara_muzica.with_audio(audio_combinat)
        return video_final

    return video_fara_muzica


if __name__ == "__main__":
    date_test = [
        {"text": "Bine ati venit la prezentarea produsului", "icon": "assets/test_icon.png",
         "audio": "assets/test_audio.mp3"},
        {"text": "Acesta este un sistem inteligent automat", "icon": "assets/test_icon.png",
         "audio": "assets/test_audio.mp3"}
    ]

    video = genereaza_video_final(
        lista_scene=date_test,
        background_path="assets/background.png",
        music_path="assets/background_music.mp3"
    )

    video.write_videofile("video_final.mp4", fps=24)
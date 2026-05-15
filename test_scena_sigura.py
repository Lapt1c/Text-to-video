# test_scena_singura.py
from engine import creeaza_scena
scena = creeaza_scena(
    text_ecran="Test pozitionare text",
    icon_path="assets/icons/generic.png",
    audio_path="assets/audio/test_s1.mp3",
    background_path="assets/backgrounds/background_blue.png"
)
scena.write_videofile("output/test_scena.mp4", fps=24)
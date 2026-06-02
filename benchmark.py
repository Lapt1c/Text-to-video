"""
benchmark.py - Modul independent de testare a performantei (Telemetrie)
Masoara End-to-End RTF (Real-Time Factor) si face analiza Bottleneck
fara a modifica fisierele de productie ale echipei.
"""
from nltk.translate.bleu_score import sentence_bleu, SmoothingFunction
import evaluate
from transformers import GPT2LMHeadModel, GPT2TokenizerFast
import torch


import time
import os
import sys



def bleu_score(hypothesis: str, references: list[str]) -> float:
    tokenized_hypothesis = hypothesis.split()
    tokenized_references = [ref.split() for ref in references]
    smoothing = SmoothingFunction().method1
    return sentence_bleu(tokenized_references, tokenized_hypothesis, smoothing_function=smoothing)

def sari_score(source: str, hypothesis: str, references: list[str]) -> float:
    sari = evaluate.load("sari")
    result = sari.compute(
        sources=[source],
        predictions=[hypothesis],
        references=[[ref for ref in references]]
    )
    return result["sari"]

def perplexity_score(text: str, model_name: str = "gpt2") -> float:
    tokenizer = GPT2TokenizerFast.from_pretrained(model_name)
    model = GPT2LMHeadModel.from_pretrained(model_name)
    model.eval()

    encodings = tokenizer(text, return_tensors="pt")
    input_ids = encodings.input_ids

    with torch.no_grad():
        outputs = model(input_ids, labels=input_ids)
        loss = outputs.loss

    return torch.exp(loss).item()



# Importam modulele echipei direct din fisierele lor
from audio_module import genereaza_audio_scene
from engine import genereaza_video_final

# Aceeasi configurare ca in main_pipeline
CONFIG = {
    "background_path": "assets/backgrounds/background_blue.png",
    "music_path": "assets/audio/background_music.mp3",
    "output_path": "output/video_benchmark.mp4",
    "volum_muzica": 0.08,
}

def _placeholder_nlp_benchmark():
    """Folosim date de test pentru a asigura un benchmark constant"""
    return {
        "titlu": "Test Metric",
        "scenes": [
            {
                "scena": 1,
                "script": "Acesta este un test de stres pentru a masura performanta sistemului.",
                "on_screen_text": "Test Performanta",
                "keyword": "welcome"
            },
            {
                "scena": 2,
                "script": "Calculam timpii de raspuns pentru API-ul Azure si motorul de randare.",
                "on_screen_text": "Metrica RTF",
                "keyword": "solution"
            }
        ]
    }

def _rezolva_iconita(keyword: str) -> str:
    cale = f"assets/icons/{keyword}.png"
    return cale if os.path.exists(cale) else "assets/icons/generic.png"


def ruleaza_benchmark():
    print("\n" + "⚙️ " * 20)
    print(" INITIERE BENCHMARK DE PERFORMANTA (TELEMETRIE)")
    print("⚙️ " * 20)

    timp_start_global = time.time()

    # 1. MASURATOARE NLP

    start_nlp = time.time()
    structura_scene = _placeholder_nlp_benchmark()
    timp_nlp = time.time() - start_nlp
    print(" ✓ [Etapa 1] NLP evaluat.")


    # 2. MASURATOARE AUDIO (AZURE)

    start_audio = time.time()
    structura_scene = genereaza_audio_scene(structura_scene)
    timp_audio = time.time() - start_audio
    print(" ✓ [Etapa 2] Audio Azure evaluat.")


    # 3. MASURATOARE MOTOR VIDEO

    start_video = time.time()
    lista_scene_engine = []
    durata_totala_video = 0.0

    for scena in structura_scene["scenes"]:
        lista_scene_engine.append({
            "text": scena.get("on_screen_text", scena.get("script", "")),
            "icon": _rezolva_iconita(scena.get("keyword", "generic")),
            "audio": scena.get("audio_path", ""),
        })
        durata_totala_video += scena.get("duration", 0.0)

    output_path = genereaza_video_final(
        lista_scene=lista_scene_engine,
        background_path=CONFIG["background_path"],
        output_path=CONFIG["output_path"],
        music_path=CONFIG["music_path"],
        volum_muzica=CONFIG["volum_muzica"],
    )
    timp_video = time.time() - start_video
    print(" ✓ [Etapa 3] Randare Video evaluata.")

    timp_total_pipeline = time.time() - timp_start_global


    # CALCUL METRICI SI RAPORTARE


    video_rtf = timp_total_pipeline / durata_totala_video if durata_totala_video > 0 else 0

    print("\n" + "█" * 65)
    print(" 📊 RAPORT DE PERFORMANTA END-TO-END (PIPELINE)")
    print("█" * 65)
    print(f" ⏱️  Durata Video Rezultat:  {durata_totala_video:.2f} secunde")
    print(f" 🚀 Timp Total Procesare:  {timp_total_pipeline:.2f} secunde")
    print(f" 📈 End-to-End Video RTF:  {video_rtf:.2f}x (Randare de {video_rtf:.1f} ori mai lenta decat timpul real)")
    print("-" * 65)
    print(" 🔍 ANALIZA BOTTLENECK (Distributia timpului):")
    print(f"    • NLP (Generare Date): {timp_nlp:.2f}s ({(timp_nlp/timp_total_pipeline)*100:.1f}%)")
    print(f"    • Audio (Azure TTS):   {timp_audio:.2f}s ({(timp_audio/timp_total_pipeline)*100:.1f}%)")
    print(f"    • Randare Video:       {timp_video:.2f}s ({(timp_video/timp_total_pipeline)*100:.1f}%)")
    print("█" * 65 + "\n")

#
if __name__ == "__main__":
    # try:
    #     ruleaza_benchmark()
    # except Exception as e:
    #     print(f"\n❌ Eroare benchmark: {e}")
    #     sys.exit(1)

    source = "The cat sat on the mat"
    hypothesis = "The cat is sitting on the mat"
    references = ["The cat is on the mat", "A cat sat on the mat"]

    print(f"BLEU:        {bleu_score(hypothesis, references):.4f}")
    print(f"SARI:        {sari_score(source, hypothesis, references):.4f}")
    print(f"Perplexity:  {perplexity_score(hypothesis):.4f}")
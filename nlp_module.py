import json

import requests
import torch
from unsloth import FastLanguageModel

model, tokenizer = FastLanguageModel.from_pretrained(
    model_name = "unsloth/Qwen2.5-7B-Instruct",
    max_seq_length = 1024,
    load_in_4bit = True,
    device_map = "cuda"
)

model.load_adapter("model_video_scripter_v1")

FastLanguageModel.for_inference(model)

def proceseaza_text(raw_input, model, tokenizer):
    torch.cuda.empty_cache()
    raw_input = f"generate script for video:{raw_input}"
    if len(raw_input) < 50:
        context_detectat = (
            "\nContext identificat: Educațional / Învățare rapidă.\n"
            "Directivă: Extinde acest subiect scurt într-o lecție interactivă și captivantă pentru public."
        )
    else:
        context_detectat = "\nContext identificat: Subiect detaliat furnizat de utilizator."

    input_final = f"{raw_input}{context_detectat}"

    system_instruction = """Ești un expert strict în redactarea de scripturi video.
    Răspunzi EXCLUSIV în format JSON valid, fără alte texte introductive sau concluzii.

    CRUCIAL - PROCES DE GÂNDIRE:
    Înainte de a genera scenele, ești OBLIGAT să completezi câmpul "plan_general_scenariu".
    Acolo vei scrie un rezumat complet, logic și cursiv al întregului videoclip (povestea cap-coadă), bazându-te pe subiect.

    REGULI STRICTE DE CONȚINUT:
    1. Generează obligatoriu între MINIM 5 și MAXIMUM 8 scene în vectorul "scenes".
    2. "script": Textul narativ citit de voce trebuie să conțină 2-3 propoziții clare, naturale, în limba română impecabilă și istoric/factual corecte.
    3. "on_screen_text": Text scurt afișat pe ecran, în română, care să aibă MAXIMUM 8 cuvinte.
    4. "keyword": OBLIGATORIU un singur cuvânt, STRICT ÎN LIMBA ROMANA, care descrie vizual scena (ex: bani, utilizator, perioada, ecuatie, programare, masina).
    5. "audio_path" trebuie să fie string gol "", iar "duration" trebuie să fie FIX 0.0 (vor fi completate de echipa de producție).

    Structura JSON-ului TREBUIE să fie exact aceasta:
    {
      "plan_general_scenariu": "Aici scrii tot firul narativ complet și desfășurat al videoclipului.",
      "titlu": "Titlul videoclipului",
      "scenes": [
        {
          "scene_number": 1,
          "script": "Textul narativ citit de voce. Acesta trebuie să fie format din 2 sau 3 propoziții coerente și atractive.",
          "on_screen_text": "Text scurt pentru ecran",
          "keyword": "history",
          "audio_path": "",
          "duration": 0.0
        }
      ]
    }"""

    prompt_formatat = (
        f"<|im_start|>system\n{system_instruction}<|im_end|>\n"
        f"<|im_start|>user\n{input_final}<|im_end|>\n"
        f"<|im_start|>assistant\n"
    )

    inputs = tokenizer([prompt_formatat], return_tensors="pt").to("cuda")

    outputs = model.generate(
        **inputs,
        max_new_tokens=550,
        use_cache=True,
        temperature=0.1,
        top_p=0.9,
        repetition_penalty=1.2,
        eos_token_id=tokenizer.eos_token_id
    )

    prompt_length = inputs.input_ids.shape[1]
    generated_tokens = outputs[0][prompt_length:]
    rezultat_text = tokenizer.decode(generated_tokens, skip_special_tokens=True)

    return rezultat_text.strip()

# --- MOD DE UTILIZARE ---
# Acum, când vrei să generezi, doar apelezi:
# script_json = genereaza_script_video("Vorbește despre cum funcționează sateliții", model, tokenizer)
# print(script_json)

import requests


def genereaza_script_prin_cloud(subiect_video):
    # Pune aici link-ul proaspăt generat de localtunnel în Colab!
    URL_SERVER_COLAB = "https://scriptul-meu-unic-og.loca.lt/generate"

    date_trimise = {"prompt": subiect_video}
    headers = {
        "Content-Type": "application/json",
        "Bypass-Tunnel-Reminder": "true"
    }

    try:
        print(f"🧠 Trimit subiectul '{subiect_video}' către procesare în Cloud GPU...")

        # AM MĂRIT TIMEOUT-UL LA 120 SECUNDE ca să aibă timp modelul să scrie tot JSON-ul
        raspuns = requests.post(URL_SERVER_COLAB, json=date_trimise, headers=headers, timeout=200)

        if raspuns.status_code == 200:
            date_primite = raspuns.json()
            return date_primite.get("script", "Nu s-a găsit cheia 'script'")
        else:
            return f"❌ Eroare server ({raspuns.status_code}): {raspuns.text}"

    except Exception as e:
        return f"❌ Nu m-am putut conecta la serverul din Colab: {e}"


if __name__ == "__main__":
    rezultat = genereaza_script_prin_cloud("Regele Mihai 1 al Romaniei")
    if rezultat:
        print("\n=== SCRIPT PRIMIT DIN COLAB ===")
        print(rezultat)
rezultat = genereaza_script_prin_cloud("Satelitii artificiali ai Pamantului")
if rezultat:
        print("\n=== SCRIPT PRIMIT DIN COLAB ===")
=======
import requests
import torch
from unsloth import FastLanguageModel

model, tokenizer = FastLanguageModel.from_pretrained(
    model_name = "unsloth/Qwen2.5-7B-Instruct",
    max_seq_length = 1024,
    load_in_4bit = True,
    device_map = "cuda"
)

model.load_adapter("model_video_scripter_v1")

FastLanguageModel.for_inference(model)

def proceseaza_text(raw_input, model, tokenizer):
    torch.cuda.empty_cache()
    raw_input = f"generate script for video:{raw_input}"
    if len(raw_input) < 50:
        context_detectat = (
            "\nContext identificat: Educațional / Învățare rapidă.\n"
            "Directivă: Extinde acest subiect scurt într-o lecție interactivă și captivantă pentru public."
        )
    else:
        context_detectat = "\nContext identificat: Subiect detaliat furnizat de utilizator."

    input_final = f"{raw_input}{context_detectat}"

    system_instruction = """Ești un expert strict în redactarea de scripturi video.
    Răspunzi EXCLUSIV în format JSON valid, fără alte texte introductive sau concluzii.

    CRUCIAL - PROCES DE GÂNDIRE:
    Înainte de a genera scenele, ești OBLIGAT să completezi câmpul "plan_general_scenariu".
    Acolo vei scrie un rezumat complet, logic și cursiv al întregului videoclip (povestea cap-coadă), bazându-te pe subiect.

    REGULI STRICTE DE CONȚINUT:
    1. Generează obligatoriu între MINIM 5 și MAXIMUM 8 scene în vectorul "scenes".
    2. "script": Textul narativ citit de voce trebuie să conțină 2-3 propoziții clare, naturale, în limba română impecabilă și istoric/factual corecte.
    3. "on_screen_text": Text scurt afișat pe ecran, în română, care să aibă MAXIMUM 8 cuvinte.
    4. "keyword": OBLIGATORIU un singur cuvânt, STRICT ÎN LIMBA ROMANA, care descrie vizual scena (ex: bani, utilizator, perioada, ecuatie, programare, masina).
    5. "audio_path" trebuie să fie string gol "", iar "duration" trebuie să fie FIX 0.0 (vor fi completate de echipa de producție).

    Structura JSON-ului TREBUIE să fie exact aceasta:
    {
      "plan_general_scenariu": "Aici scrii tot firul narativ complet și desfășurat al videoclipului.",
      "titlu": "Titlul videoclipului",
      "scenes": [
        {
          "scene_number": 1,
          "script": "Textul narativ citit de voce. Acesta trebuie să fie format din 2 sau 3 propoziții coerente și atractive.",
          "on_screen_text": "Text scurt pentru ecran",
          "keyword": "istorie",
          "audio_path": "",
          "duration": 0.0
        }
      ]
    }"""

    prompt_formatat = (
        f"<|im_start|>system\n{system_instruction}<|im_end|>\n"
        f"<|im_start|>user\n{input_final}<|im_end|>\n"
        f"<|im_start|>assistant\n"
    )

    inputs = tokenizer([prompt_formatat], return_tensors="pt").to("cuda")

    outputs = model.generate(
        **inputs,
        max_new_tokens=550,
        use_cache=True,
        temperature=0.1,
        top_p=0.9,
        repetition_penalty=1.2,
        eos_token_id=tokenizer.eos_token_id
    )

    prompt_length = inputs.input_ids.shape[1]
    generated_tokens = outputs[0][prompt_length:]
    rezultat_text = tokenizer.decode(generated_tokens, skip_special_tokens=True)

    return rezultat_text.strip()

# --- MOD DE UTILIZARE ---
# Acum, când vrei să generezi, doar apelezi:
# script_json = genereaza_script_video("Vorbește despre cum funcționează sateliții", model, tokenizer)
# print(script_json)

def genereaza_script_prin_cloud(subiect_video):
    # URL-ul primit de la localtunnel în Colab (se schimbă de fiecare dată când repornești Colab-ul)
    URL_SERVER_COLAB = "https://purple-hoops-sleep.loca.lt/generate"

    # Payload-ul exact în formatul pe care îl așteaptă FastAPI (clasa ScriptRequest)
    date_trimise = {"prompt": subiect_video}

    try:
        print(f" Trimit subiectul '{subiect_video}' către procesare în Cloud GPU...")

        # Facem cererea HTTP POST către serverul din Colab
        raspuns = requests.post(URL_SERVER_COLAB, json=date_trimise, timeout=30)

        if raspuns.status_code == 200:
            date_primite = raspuns.json()
            # Extregem string-ul JSON generat de rețeaua neurală
            script_curat = date_primite["script"]
            return script_curat
        else:
            print(f" Eroare server ({raspuns.status_code}): {raspuns.text}")
            return None

    except Exception as e:
        print(f" Nu m-am putut conecta la serverul din Colab: {e}")
        return None

rezultat = genereaza_script_prin_cloud("Satelitii artificiali ai Pamantului")
if rezultat:
        print("\n=== SCRIPT PRIMIT DIN COLAB ===")
        print(rezultat)
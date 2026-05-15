import os
import json
import time
import pandas as pd
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.getenv("GROQ_API_KEY")
)

NUME_DOSAR = "dataset_local"
CALE_CSV = os.path.join(NUME_DOSAR, "train_data_sintetic.csv")

if not os.path.exists(NUME_DOSAR):
    os.makedirs(NUME_DOSAR)

TINTA_MOSTRE = 1100
MOSTRE_PER_BATCH = 5  # <--- Scădem la 5 ca să nu mai taie textul din cauza lungimii!

categorii_subiecte = [
    "Ghiduri practice WikiHow (ex: cum se repară o priză, cum se cultivă roșiile)",
    "Descrieri tehnice și auto (ex: review dotări mașini, componente PC)",
    "Ghiduri de viață și Life Hacks (ex: cum să îți organizezi timpul, cum cureți petele)",
    "Tutoriale software și tech (ex: cum instalezi Windows, baze de date pentru începători)",
    "Prezentări de produse și marketing (ex: unelte de bricolaj, electrocasnice)"
]

inputs_totale = []
targets_totale = []

print("🚀 Pornim generarea antiglonț (JSON Mode activat + Batch mic)...")

pas = 0
while len(inputs_totale) < TINTA_MOSTRE:
    categoria_curenta = categorii_subiecte[pas % len(categorii_subiecte)]

    # Pentru JSON Mode, rădăcina trebuie să fie un obiect {}, nu un array [] direct
    prompt_batch = f"""Generează un obiect JSON care să conțină o listă numită "mostre" cu exact {MOSTRE_PER_BATCH} elemente unice pentru categoria: {categoria_curenta}.

Fiecare element din listă trebuie să aibă structura exactă:
{{
  "input": "generate script for video: [Nume Subiect]",
  "target": {{
    "titlu": "[Titlu]",
    "scenes": [
      {{
        "scene_number": 1,
        "script": "[Descriere acțiune]",
        "on_screen_text": "[Text video]",
        "keyword": "[Cuvânt cheie]",
        "audio_path": "",
        "duration": 0.0
      }}
    ]
  }}
}}

REGULI CRUCIALE:
1. "audio_path" trebuie să fie string gol "".
2. "duration" trebuie să fie 0.0.
3. Fiecare target trebuie să aibă între 4 și 6 scene în listă.
4. Structura de retur TREBUIE să fie obligatoriu: {{"mostre": [...]}}"""

    try:
        # Apelăm Groq forțând JSON Mode prin response_format
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt_batch}],
            temperature=0.7,
            response_format={"type": "json_object"}  # <--- Asta îl obligă să returneze JSON valid!
        )

        text_curat = response.choices[0].message.content.strip()
        date_generate = json.loads(text_curat)

        # Extragem lista din cheia "mostre"
        batch_liste = date_generate.get("mostre", [])

        for item in batch_liste:
            if "input" in item and "target" in item:
                inputs_totale.append(item["input"])

                # Transformăm structura JSON local în text brut pe un singur rând pentru CSV
                target_compacted = json.dumps(item["target"], ensure_ascii=False)
                targets_totale.append(target_compacted)

        print(f"⚡ Batch-ul {pas + 1} procesat impecabil! Progres: {len(inputs_totale)} / {TINTA_MOSTRE}")

        # Fiind batch-ul mic, lăsăm doar o secundă pauză, merge brici
        time.sleep(1)

    except Exception as e:
        print(f"⚠️ Eroare temporară la batch-ul {pas + 1}: {e}. Trecem mai departe...")
        time.sleep(30)

    pas += 1

# Salvarea finală în dataframe și export CSV
df = pd.DataFrame({
    "input": inputs_totale[:TINTA_MOSTRE],
    "target": targets_totale[:TINTA_MOSTRE]
})

df.to_csv(CALE_CSV, index=False, encoding="utf-8")
print(f"\n🎉 AM REUȘIT! Dataset-ul salvat complet în: '{CALE_CSV}'")
print(f"Linii totale în fișier: {len(df)}")
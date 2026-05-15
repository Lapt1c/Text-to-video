import os
import pandas as pd
from dotenv import load_dotenv
from openai import OpenAI

# Încărcăm variabilele din .env (unde ai cheia OPENAI_API_KEY)
load_dotenv()

# Inițializăm clientul OpenAI (asigură-te că folosești sintaxa din proiectul tău)
# Dacă folosești clientul clasic: client = OpenAI()
# Rămânem pe structura ta din apelurile trecute:
# client.responses.create(...)
client = OpenAI()
# 1. LOGICĂ DE DOSAR: Creăm sau verificăm dacă există folderul unde salvăm datele
N_MOSTE = 1000  # Pune 1000 sau 2000 pentru setul complet de antrenare
NUME_DOSAR = "dataset_local"
CALE_CSV = os.path.join(NUME_DOSAR, "train_data_sintetic.csv")

if not os.path.exists(NUME_DOSAR):
    os.makedirs(NUME_DOSAR)
    print(f"📁 Dosarul '{NUME_DOSAR}' a fost creat de la zero!")
else:
    print(f"📁 Dosarul '{NUME_DOSAR}' există deja. Fișierul va fi suprascris.")

# 2. Listă de nișe/teme pentru a asigura diversitatea datelor (T5 trebuie să vadă de toate)
nise = [
    "Tech & Gadgets", "Frumusețe & Skin Care", "Fitness & Nutriție",
    "Finanțe & Crypto", "Imobiliare", "Auto & Tuning", "Gătit & Rețete",
    "Travel & Turism", "Modă & Stil", "Gaming & Console"
]

tipuri_video = [
    "Reclamă agresivă de vânzare directă",
    "Video educațional de tipul 'Știai că?'",
    "TikTok viral cu hook puternic",
    "Review sincer de produs",
    "Prezentare cinematică de brand"
]

inputs = []
targets = []

print(f"🚀 Pornim generarea a {N_MOSTE} de mostre. Stai relaxat...")

# Generăm în buclă
for i in range(N_MOSTE):
    # Alegem dinamic o nișă și un tip de video ca să nu se repete tiparele
    nisa_curenta = nise[i % len(nise)]
    tip_curent = tipuri_video[i % len(tipuri_video)]

    # Pasul A: Îi cerem mai întâi un subiect/idee de produs în funcție de nișă
    # (Facem asta ca să avem inputuri ultra-realiste, cum ar fi "Mască de față cu cărbune" sau "Tastatură mecanică RGB")
    prompt_subiect = f"Dă-mi un singur exemplu scurt de produs sau serviciu pentru nișa '{nisa_curenta}'. Răspunde doar cu numele produsului, maxim 4 cuvinte."

    try:
        res_subiect = client.responses.create(
            model="gpt-5.4-mini",
            input=prompt_subiect,
            store=False
        )
        produs = res_subiect.output_text.strip().replace('"', '')

        # Formăm comanda (Inputul pentru T5)
        input_text = f"generate {tip_curent.lower()} script for video: {produs}"

        # Pasul B: Generăm target-ul formatat special în scene separate prin ###
        prompt_scenariu = f"""Ești un scenarist profesionist de reclame și clipuri scurte.
Task-ul tău este să scrii un scenariu complet pentru: '{input_text}'.

REGULI STRICTE DE FORMAT:
1. Structurează textul în MINIM 4 și MAXIM 6 scene.
2. Rulează formatul EXACT așa, despărțit prin marcajul ' ### ':
Scene 1: [descriere acțiune și ce se zice] ### Scene 2: [descriere acțiune] ### Scene 3: ...
3. NU pune linii noi, NU folosi caractere speciale, NU pune bullet points.
4. Întoarce doar string-ul continuu cu marcajele ' ### '. Fără introduceri, fără explicații.

Exemplu de output acceptat:
Scene 1: Close-up cu produsul pe masă și o voce energică ### Scene 2: Cineva folosește produsul și zâmbește ### Scene 3: Detaliu cu logo-ul și text pe ecran."""

        res_scenariu = client.responses.create(
            model="gpt-5.4-mini",
            input=prompt_scenariu,
            store=False
        )

        target_text = res_scenariu.output_text.strip()

        # Salvăm în liste
        inputs.append(input_text)
        targets.append(target_text)

        if (i + 1) % 10 == 0:
            print(f"✅ Am generat {i + 1} / {N_MOSTE} mostre...")

    except Exception as e:
        print(f"❌ Eroare la mostra {i}: {e}. Mergem mai departe...")
        continue

# 3. SUPRASCRIERE/CREARE: Salvăm dataframe-ul direct în folderul creat
df = pd.DataFrame({"input": inputs, "target": targets})
df.to_csv(CALE_CSV, index=False, encoding="utf-8")

print(f"\n🎉 GATA! Fișierul a fost salvat cu succes în: '{CALE_CSV}'")
print(f"Total mostre valide generate: {len(df)}")
# ================================================================
#  BRIEF PERSOANA 1 - Responsabil NLP & Logica (Arhitectul de Continut)
#  Fisier: nlp_module.py
# ================================================================
#
#  CE TREBUIE SA FACI:
#  Creeaza un fisier nlp_module.py in radacina proiectului.
#  Acesta trebuie sa contina o singura functie principala: proceseaza_text()
#
#  INTERFATA ASTEPTATA (nu schimba numele functiei sau structura JSON!):
#
#  INPUT:
#    text_brut (str) - textul introdus de utilizator in interfata Streamlit
#
#  OUTPUT:
#    dict cu structura EXACT ca mai jos (main_pipeline.py asteapta acest format)
#
#  EXEMPLU OUTPUT:
#  {
#    "titlu": "Titlul Prezentarii",
#    "scenes": [
#      {
#        "scene_number": 1,
#        "script": "Textul narativ citit de voce (2-3 propozitii)",
#        "on_screen_text": "Text scurt afisat pe ecran (max 8 cuvinte)",
#        "keyword": "un singur cuvant in engleza pentru iconita (ex: money, user, chart)",
#        "audio_path": "",     <- LASA GOL, Persoana 2 va completa
#        "duration": 0.0       <- LASA 0.0, Persoana 2 va completa
#      },
#      ... (5-8 scene total)
#    ]
#  }
#
#  TASK 1 - PROMPT ENGINEERING:
#    - Conecteaza-te la OpenAI GPT-4 folosind cheia din .env (OPENAI_API_KEY)
#    - Trimite textul utilizatorului cu un system prompt care forteaza output JSON
#    - Promptul trebuie sa ceara explicit: titlu, 5-8 scene, script, on_screen_text, keyword
#
#  TASK 2 - VALIDARE TEXT:
#    - Daca textul e sub 50 caractere: arunca ValueError("Textul este prea scurt (min 50 caractere)")
#    - Daca textul e peste 3000 caractere: trunchiaza la 3000 si afiseaza avertisment
#
#  TASK 3 - KEYWORD MATCHING:
#    Lista de iconite disponibile (Persoana 4 le va pune in assets/icons/):
#    ["chart", "education", "generic", "money", "marketing", "programming",
#     "rocket", "settings", "solution", "team", "thanks", "user", "welcome"]
#    Daca keyword-ul din AI nu e in lista -> inlocuieste cu "generic"
#
#  HINT implementare:
#    import openai, json, os
#    from dotenv import load_dotenv
#    load_dotenv()
#    client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
#
#  PROMPT RECOMANDAT (copiaza-l in system prompt):
#    "Esti un asistent specializat in crearea de scripturi pentru videoclipuri.
#     Primesti un text si il transformi intr-o structura JSON cu 5-8 scene.
#     Raspunde DOAR cu JSON valid, fara text in plus, fara ```json.
#     Structura JSON trebuie sa fie: { titlu, scenes: [{scene_number, script,
#     on_screen_text, keyword, audio_path: '', duration: 0.0}] }"
#
# ================================================================

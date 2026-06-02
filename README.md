# 🎬 AI Video Animation Tool

![Python Version](https://img.shields.io/badge/python-3.9%2B-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat&logo=Streamlit&logoColor=white)
![Azure](https://img.shields.io/badge/azure-%230072C6.svg?style=flat&logo=microsoftazure&logoColor=white)
![HuggingFace](https://img.shields.io/badge/%F0%9F%A4%97%20Hugging%20Face-Models-orange)

Un sistem inteligent, bazat pe microservicii și modele de limbaj de mari dimensiuni (LLM), capabil să transforme descrieri textuale nestructurate în videoclipuri animate scurte, sincronizate perfect cu o narațiune audio generată prin Inteligență Artificială. 

Proiectul este gândit pentru a ajuta echipele de business (Agile) și creatorii de conținut educațional să valideze vizual idei în timp record.

---

## ✨ Funcționalități Principale

* 🧠 **Procesare NLP (Text-to-Script):** Rezumă și segmentează inputul utilizatorului în scene logice folosind un model LLM (ex: Qwen 2.5) hostat în cloud.
* 🎙️ **Sinteză Vocală Neurală (Azure TTS):** Generează voce naturală în limba română și calculează timpii exacți de sincronizare (*timestamps*) pentru fiecare cuvânt.
* 🎥 **Asamblare Video Dinamică:** Asamblează automat cadrele (text on-screen, fundaluri, muzică și iconițe mapate contextual) folosind `MoviePy`.
* 📊 **Telemetrie și Benchmark:** Modul dedicat pentru calculul timpilor de procesare (RTF) și analiza gâtuirilor (Bottleneck Analysis).
* 🧪 **Evaluare Lingvistică:** Calcul automat al scorurilor BLEU, SARI și Perplexity pentru a măsura performanța științifică a modelului LLM.

---

## 🏗️ Arhitectura Sistemului

Sistemul utilizează o arhitectură de tip pipeline hibrid (Local + Cloud):

1. **Frontend / UI (Local):** Aplicație web dezvoltată cu `Streamlit`.
2. **Motor Cognitiv (Cloud):** API conectat la Google Colab (via Localtunnel) pentru inferență LLM pe GPU.
3. **Modul Audio (Cloud):** Integrare cu Microsoft Azure Cognitive Speech Services.
4. **Motor Video (Local):** Randare compusă din elemente vizuale folosind `Pillow` și `MoviePy`.

---

## 🚀 Instalare și Configurare

### 1. Clonarea repository-ului
```bash
git clone [https://github.com/username-ul-tau/nume-repo.git](https://github.com/username-ul-tau/nume-repo.git)
cd nume-repo

2. Crearea mediului virtual și instalarea dependențelor


# Creare mediu virtual
python -m venv .venv

# Activare (Windows)
.venv\Scripts\activate

# Instalare pachete necesare
pip install streamlit moviepy Pillow python-dotenv azure-cognitiveservices-speech transformers evaluate torch nltk sacrebleu sacremoses
 ```


3. Configurarea Variabilelor de Mediu


```bash
AZURE_SPEECH_KEY=cheia_ta_secreta_aici
AZURE_REGION=germanywestcentral
```

💻 Mod de Utilizare
1. Pornirea Aplicației Principale (Interfața Web)
Aplicația principală trebuie pornită prin serverul Streamlit:
```bash
streamlit run main_app.py
```
📦 Proiect-Text-To-Video
```bash
 ┣ 📂 assets/              # Resurse media (iconițe, fundaluri, muzică)
 ┣ 📂 output/              # Fșierele video finale (.mp4) și subtitrările (.srt)
 ┣ 📜 main_app.py          # Interfața utilizator (Streamlit Frontend)
 ┣ 📜 main_pipeline.py     # Orchestratorul care leagă toate modulele
 ┣ 📜 nlp_module.py        # Conectarea la LLM și procesarea textului
 ┣ 📜 audio_module.py      # Integrarea Azure TTS
 ┣ 📜 engine.py            # Motorul de randare video (MoviePy)
 ┣ 📜 benchmark.py         # Modulul de telemetrie (Performanță / RTF)
 ┣ 📜 evaluare_metrice.py  # Modulul de evaluare academică (BLEU, SARI)
 ┣ 📜 .env                 # Fișierul cu secrete și API Keys (ascuns)
 ┗ 📜 README.md            # Documentația proiectului
```
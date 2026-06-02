import streamlit as st
from main_pipeline_2 import ruleaza_pipeline
import time
import csv
import os
# Importăm funcțiile științifice făcute de colegul tău (Persoana 4)
from evaluare_metrice import bleu_score, sari_score, perplexity_score

st.set_page_config(page_title="AI Video Animation Tool", layout="wide")

st.markdown("""
<style>
.block-container { padding-top: 2rem; padding-bottom: 6rem; max-width: 900px; }
[data-testid="stChatMessage"] { padding: 0.75rem 1rem; border-radius: 1rem; margin-bottom: 0.5rem; }
header[data-testid="stHeader"] { background: transparent; }
</style>
""", unsafe_allow_html=True)

# --- MENIUL LATERAL PENTRU CERCETĂTOR ---
with st.sidebar:
    st.header("🔬 Mod Cercetător")
    st.caption("Activează evaluarea științifică a textului generat.")
    mod_evaluare = st.checkbox("Activează calculul metricilor")

    text_referinta = ""
    if mod_evaluare:
        st.warning("Pentru calculul BLEU și SARI, trebuie să oferiți 'Baremul' (textul ideal uman).")
        text_referinta = st.text_area("Scenariul de referință (uman):", height=150)


def log_to_csv(prompt, duration, status, bleu="N/A", sari="N/A", ppl="N/A"):
    file_exists = os.path.isfile("rezultate_experimente.csv")
    with open("rezultate_experimente.csv", mode='a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["Timestamp", "Prompt", "Durata (s)", "BLEU", "SARI", "Perplexity", "Status"])
        writer.writerow([time.strftime("%Y-%m-%d %H:%M:%S"), prompt, f"{duration:.2f}", bleu, sari, ppl, status])


st.title("AI Video Animation Tool")
st.caption("Transformă descrieri textuale în conținut video animat.")

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Introduceți descrierea pentru generarea videoclipului."}]

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg.get("video"):
            st.video(msg["video"])
        if msg.get("metrics"):
            m = msg["metrics"]
            col1, col2, col3, col4 = st.columns(4)
            col1.metric("Durată Totală", f"{m['duration']:.1f} s")
            if m.get("BLEU"):
                col2.metric("BLEU (Precizie)", f"{m['BLEU']:.4f}")
                col3.metric("SARI (Simplificare)", f"{m['SARI']:.2f}")
                col4.metric("Perplexity (Fluență)", f"{m['PPL']:.2f}")

prompt = st.chat_input("Introduceți descrierea aici...")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        if mod_evaluare and not text_referinta.strip():
            st.error(
                "Atenție: Ai activat Modul Cercetător, dar nu ai introdus Textul de Referință în meniul din stânga!")
            st.stop()

        with st.spinner("Se procesează și generează videoclipul prin pipeline-ul AI..."):
            start_time = time.time()
            try:
                # Acum preluam ambele rezultate (Video + JSON-ul cu text)
                video_path, structura_scene = ruleaza_pipeline(prompt)

                exec_duration = time.time() - start_time

                # Extragem tot textul generat de AI într-un singur string continuu
                text_ai = " ".join([scena.get("script", "") for scena in structura_scene["scenes"]])

                metrics_dict = {"duration": exec_duration}

                # Dacă e activat Modul Cercetător, calculăm automat scorurile
                if mod_evaluare:
                    with st.spinner("Se calculează metricile NLP (BLEU, SARI, Perplexity)..."):
                        scor_bleu = bleu_score(text_ai, [text_referinta])
                        scor_sari = sari_score(prompt, text_ai, [text_referinta])
                        scor_ppl = perplexity_score(text_ai)

                        metrics_dict.update({
                            "BLEU": scor_bleu,
                            "SARI": scor_sari,
                            "PPL": scor_ppl
                        })

                        log_to_csv(prompt, exec_duration, "SUCCES", f"{scor_bleu:.4f}", f"{scor_sari:.2f}",
                                   f"{scor_ppl:.2f}")
                else:
                    log_to_csv(prompt, exec_duration, "SUCCES")

                st.success("Videoclipul a fost generat cu succes.")
                st.video(video_path)

                if mod_evaluare:
                    st.info("Rezultatele științifice au fost salvate automat în fișierul `rezultate_experimente.csv`.")
                    col1, col2, col3 = st.columns(3)
                    col1.metric("BLEU (Acuratețe)", f"{metrics_dict['BLEU']:.4f}")
                    col2.metric("SARI (Simplificare)", f"{metrics_dict['SARI']:.2f}")
                    col3.metric("Perplexity (Fluență)", f"{metrics_dict['PPL']:.2f}")

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": "Procesare finalizată.",
                    "video": video_path,
                    "metrics": metrics_dict
                })

            except Exception as e:
                log_to_csv(prompt, time.time() - start_time, f"EROARE: {str(e)}")
                st.error(f"Eroare la procesare: {e}")
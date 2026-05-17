import streamlit as st
from main_pipeline import ruleaza_pipeline
import base64
import os

st.set_page_config(page_title="AI Video Tool", layout="wide")
st.title("🎬 AI Video Animation Tool")

if "istoric_videoclipuri" not in st.session_state:
    st.session_state.istoric_videoclipuri = []

if "tema" not in st.session_state:
    st.session_state.tema = "Dark"

def incarca_fundal_local(cale_imagine):
    if os.path.exists(cale_imagine):
        with open(cale_imagine, "rb") as f:
            encoded = base64.b64encode(f.read()).decode()
        return f"data:image/png;base64,{encoded}"
    return ""

fundaluri = {
    "Dark": f'url("{incarca_fundal_local("assets/backgrounds/background_dark.jpg")}")',
    "Light": "linear-gradient(180deg, #2c2f36 0%, #131518 100%)",
    "Original Blue": f'url("{incarca_fundal_local("assets/backgrounds/background_blue.png")}")'
}

imagine_curenta = fundaluri.get(st.session_state.tema, "")

if imagine_curenta:
    st.markdown(f"""
        <style>
        [data-testid="stAppViewContainer"] {{
            /* Am schimbat în 'background' ca să accepte și imagini și linear-gradient */
            background: {imagine_curenta} !important;
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }}

        /* Restul rămâne la fel: facem containerele transparente */
        [data-testid="stHeader"], [data-testid="stMainBlockContainer"] {{
            background-color: transparent !important;
        }}

        /* Caseta de jos (Glassmorphism) */
        div[data-testid="stVerticalBlockBorderWrapper"]:has(.ancora-fund) {{
            margin-top: auto !important;
            background-color: rgba(17, 20, 26, 0.75) !important;
            backdrop-filter: blur(10px);
            padding: 25px;
            border-radius: 16px;
            border: 1px solid rgba(255, 255, 255, 0.1);
        }}
        </style>
        <div class="ancora-fund"></div>
    """, unsafe_allow_html=True)

zona_feed_videos = st.container()

with zona_feed_videos:
    if st.session_state.istoric_videoclipuri:
        st.subheader("📺 Rezultate Generate")
        for idx, item in enumerate(st.session_state.istoric_videoclipuri):
            numar_video = idx + 1
            with st.container():
                st.markdown(f"#### 🎥 Video #{numar_video} — *\"{item['prompt'][:90]}...\"*")
                st.video(item["cale_video"])

                col_spatiu, col_buton = st.columns([5, 1])
                with col_buton:
                    with open(item["cale_video"], "rb") as f:
                        st.download_button(
                            label="⬇️ Descarcă Video",
                            data=f,
                            file_name=f"video_final_{numar_video}.mp4",
                            mime="video/mp4",
                            key=f"download_{numar_video}",
                            use_container_width=True
                        )
                st.markdown("<hr style='margin: 20px 0; border-color: rgba(255,255,255,0.1);'>", unsafe_allow_html=True)
    else:
        st.info("👋 Introduceți un text mai jos și apăsați butonul pentru a genera primul videoclip.")

zona_input_jos = st.container()

with zona_input_jos:
    col_stanga, col_dreapta = st.columns([4, 1])

    with col_stanga:
        text_input = st.text_area(
            "Introdu descrierea produsului sau conținutului educațional:",
            height=90,
            placeholder="Ex: Aplicația noastră ajută..."
        )

        if st.button("🚀 Generează Video", type="primary"):
            if len(text_input) < 50:
                st.error("Textul este prea scurt! Minim 50 de caractere.")
            else:
                with st.spinner("Se generează video..."):
                    try:
                        video_path = ruleaza_pipeline(text_input)
                        st.session_state.istoric_videoclipuri.append({
                            "prompt": text_input,
                            "cale_video": video_path
                        })
                        st.rerun()
                    except Exception as e:
                        st.error(f"Eroare: {e}")

    with col_dreapta:
        lista_teme = ["Dark", "Light", "Original Blue"]
        tema_selectata = st.selectbox(
            "🎨 Schimbă Fundalul",
            options=lista_teme,
            index=lista_teme.index(st.session_state.tema)
        )

        if tema_selectata != st.session_state.tema:
            st.session_state.tema = tema_selectata
            st.rerun()
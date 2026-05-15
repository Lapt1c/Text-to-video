# ================================================================
#  BRIEF PERSOANA 4 - Responsabil UI & Assets (Managerul de Resurse)
#  Fisiere: app.py + assets/icons/ + assets/backgrounds/ + assets/fonts/
# ================================================================
#
#  TASK 1 - ASSET MANAGEMENT (iconite):
#  Descarca un pachet de iconite PNG pe fond transparent (stil flat/outline).
#  Surse gratuite recomandate: https://www.flaticon.com sau https://icons8.com
#  Denumeste-le EXACT cu numele de mai jos si pune-le in assets/icons/:
#
#  Lista OBLIGATORIE (folosita de Persoana 1 - keyword matching):
#    assets/icons/chart.png
#    assets/icons/education.png
#    assets/icons/generic.png       <- iconita default cand keyword e necunoscut
#    assets/icons/marketing.png
#    assets/icons/money.png
#    assets/icons/programming.png
#    assets/icons/rocket.png
#    assets/icons/settings.png
#    assets/icons/solution.png
#    assets/icons/team.png
#    assets/icons/thanks.png
#    assets/icons/user.png
#    assets/icons/welcome.png
#
#  Dimensiune recomandata: 512x512 px, fond transparent (PNG cu alpha)
#  Stil: alb sau albastru deschis (sa iasa pe fundaluri inchise)
#
#  TASK 2 - INTERFATA STREAMLIT:
#  Creeaza fisierul app.py cu urmatoarea structura:
#
#  import streamlit as st
#  from main_pipeline import ruleaza_pipeline
#
#  st.set_page_config(page_title="AI Video Tool", layout="wide")
#  st.title("🎬 AI Video Animation Tool")
#
#  text_input = st.text_area("Introdu descrierea produsului sau continutului educational:",
#                             height=200, placeholder="Ex: Aplicatia noastra ajuta...")
#
#  if st.button("🚀 Genereaza Video", type="primary"):
#      if len(text_input) < 50:
#          st.error("Textul este prea scurt! Minim 50 de caractere.")
#      else:
#          with st.spinner("Se genereaza video... (poate dura 1-2 minute)"):
#              try:
#                  video_path = ruleaza_pipeline(text_input)
#                  st.success("✅ Video generat cu succes!")
#                  st.video(video_path)
#                  with open(video_path, "rb") as f:
#                      st.download_button("⬇️ Descarca Video", f, "video_final.mp4", "video/mp4")
#              except Exception as e:
#                  st.error(f"Eroare: {e}")
#
#  Ruleaza cu: streamlit run app.py
#
#  TASK 3 - DESIGN SABLOANE:
#  Pregateste 2-3 imagini de fundal 1920x1080px in assets/backgrounds/:
#    - background_blue.png    <- fundal corporate (albastru inchis, gradient)
#    - background_dark.png    <- fundal dark mode (negru/gri)
#    - background_light.png   <- fundal light (alb/gri deschis)
#
#  Descarca un font modern si pune-l in assets/fonts/:
#    - Montserrat-Bold.ttf    <- folosit de engine.py pentru text overlay
#  Sursa: https://fonts.google.com/specimen/Montserrat
#  Descarca -> "Download family" -> extrage Montserrat-Bold.ttf
#
# ================================================================

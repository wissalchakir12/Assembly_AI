import streamlit as st
import assemblyai as aai
from agno.agent import Agent
from agno.models.mistral import MistralChat
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
import os
from dotenv import load_dotenv

# --- Charger .env ---
load_dotenv()

# --- CONFIGURATION des APIs ---
aai.settings.api_key = os.getenv("ASSEMBLYAI_API_KEY")
mistral_api_key = os.getenv("MISTRAL_API_KEY")

# Vérification des clés
if not aai.settings.api_key:
    st.error("❌ ASSEMBLYAI_API_KEY non trouvé !")
if not mistral_api_key:
    st.error("❌ MISTRAL_API_KEY non trouvé ! ")

# --- Agent Mistral via Agno ---
agent = Agent(
    model=MistralChat(id="mistral-small-latest", api_key=mistral_api_key)
)

# --- Streamlit UI ---
st.title("🎤 Transcription & Résumé Agent")
uploaded_file = st.file_uploader("Upload un fichier audio (mp3, wav)", type=["mp3", "wav"])

if uploaded_file is not None:
    # Sauvegarde temporaire
    temp_path = "temp_audio.wav"
    with open(temp_path, "wb") as f:
        f.write(uploaded_file.read())

    st.info("⏳ Transcription en cours avec AssemblyAI...")

    try:
        # --- Transcription AssemblyAI ---
        transcriber = aai.Transcriber()
        transcript = transcriber.transcribe(temp_path)

        if transcript.status == "completed":
            st.success("✅ Transcription terminée !")

            # --- Transcription brute plus lisible ---
            readable_text = transcript.text.replace("\n\n", "\n\n---\n\n")  # sépare les paragraphes
            st.text_area(
                "Transcription brute lisible :",
                value=readable_text,
                height=400,
                max_chars=None,
                placeholder="Transcription en cours...",
            )

            # --- Résumé avec Mistral ---
            st.info("⏳ Génération du résumé avec Mistral...")
            response = agent.run(f"Explique et résume ce texte : {transcript.text}")

            st.success("✅ Résumé généré !")
            st.write(response.content)

            # --- Génération PDF ---
            if st.button("📄 Exporter en PDF"):
                styles = getSampleStyleSheet()
                doc = SimpleDocTemplate("resume.pdf")
                elements = []

                elements.append(Paragraph("Résumé de l'audio", styles["Title"]))
                elements.append(Spacer(1, 12))
                elements.append(Paragraph(response.content, styles["Normal"]))

                doc.build(elements)

                with open("resume.pdf", "rb") as pdf_file:
                    st.download_button(
                        label="Télécharger le PDF",
                        data=pdf_file,
                        file_name="resume.pdf",
                        mime="application/pdf",
                    )
        else:
            st.error("❌ Erreur lors de la transcription")

    except Exception as e:
        st.error(f"❌ Une erreur est survenue : {e}")

Transcription & Résumé Audio avec Streamlit, AssemblyAI et Mistral

Ce projet est une application web interactive développée avec Streamlit qui permet de :

Télécharger un fichier audio (mp3 ou wav)

Transcrire l’audio en texte grâce à AssemblyAI

Résumer et expliquer le contenu du texte avec Mistral via le framework Agno

Exporter le résumé généré dans un fichier PDF

⚙️ Fonctionnalités

Upload Audio : L’utilisateur peut télécharger un fichier audio depuis son ordinateur.

Transcription Automatique : Le fichier audio est transcrit en texte lisible.

Résumé avec IA : Le texte transcrit est résumé et expliqué par le modèle Mistral.

Export PDF : Possibilité de télécharger le résumé sous forme de document PDF.

Interface Interactive : Tout est réalisé via une interface simple et intuitive avec Streamlit.

🛠 Technologies utilisées

Python 3.11+

Streamlit pour l’interface web

AssemblyAI pour la transcription audio

Agno + MistralChat pour le résumé et l’explication du texte

ReportLab pour générer des fichiers PDF

dotenv pour gérer les variables d’environnement (API keys)

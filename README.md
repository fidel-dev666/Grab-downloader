# Grab

![Aperçu de Grab](docs/apercu.png)

Télécharge des vidéos en MP4 ou MP3, en local, avec une interface web.

## Installation

Il faut Python (version récente) et ffmpeg.

    pip install -r requirements.txt
    python app.py

Ouvre http://localhost:5000

Les fichiers sont aussi gardés dans le dossier downloads/.
Utilise l'outil seulement pour des contenus que tu as le droit de télécharger.

## Spotify

Grab utilise spotDL, qui lit les infos sur Spotify et récupère l'audio sur YouTube.
Si Spotify refuse les requêtes, crée une app sur developer.spotify.com (compte Premium demandé) puis définis les variables SPOTIFY_CLIENT_ID et SPOTIFY_CLIENT_SECRET avant de lancer app.py. Ne mets jamais ces clés sur GitHub.

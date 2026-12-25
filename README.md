<div align="center">

# ⚡ Grab

**Colle un lien. Récupère ta vidéo.**

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-local-000000?logo=flask&logoColor=white)
![yt-dlp](https://img.shields.io/badge/yt--dlp-1000%2B%20sites-FF6B57)
![PRs](https://img.shields.io/badge/PRs-bienvenues-1ED760)

![Aperçu de Grab](docs/apercu.png)

</div>

## ✨ Fonctionnalités

| | |
|---|---|
| 🎬 **MP4** | Jusqu’à 4K ou 8K, si la source le propose |
| 🎵 **MP3** | Extraction de l’audio |
| 📚 **Playlists** | Regroupées et numérotées dans un zip |
| 🟢 **Spotify** | Via spotDL, qui cherche les morceaux sur YouTube |
| 🖼️ **Images** | Via gallery-dl |
| 📏 **Taille estimée** | Selon le format et la qualité |
| 🎨 **Interface** | Effet verre, fond animé, curseur désactivable |

## 🚀 Installation

Il faut **Python 3** et **ffmpeg**.

```bash
git clone https://github.com/fidel-dev666/Grab-downloader
cd Grab-downloader
python3 -m venv .venv
source .venv/bin/activate      # Windows : .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Ouvre ensuite **http://localhost:5000**.

## 🛠️ Dépannage

<details>
<summary><b>Un lien ne marche plus</b></summary>

Mets les outils à jour : `pip install -U yt-dlp gallery-dl spotdl`
</details>

<details>
<summary><b>Spotify refuse les requêtes</b></summary>

Crée une app sur developer.spotify.com (compte Premium demandé), puis définis `SPOTIFY_CLIENT_ID` et `SPOTIFY_CLIENT_SECRET`. Ne mets jamais ces clés sur GitHub.
</details>

## 🧱 Construit avec

[yt-dlp](https://github.com/yt-dlp/yt-dlp) · [spotDL](https://github.com/spotDL/spotify-downloader) · [gallery-dl](https://github.com/mikf/gallery-dl) · [Flask](https://flask.palletsprojects.com)

## ⚖️ Usage

Télécharge uniquement des contenus que tu as le droit de copier. Voir [LICENSE](LICENSE).

<div align="center">

⭐ **Si Grab te sert, mets une étoile !**

</div>

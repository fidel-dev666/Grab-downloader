<div align="center">

  <img src="docs/grab-banner.png" alt="GRAB — Drop a Link. Get Your Media." width="100%">

  <br>

  <h1>⚡ GRAB</h1>

  <p><strong>Drop a link. Get your media.</strong></p>
  <p>A lightweight, modern, local media downloader.</p>

  <p>
    <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
    <img src="https://img.shields.io/badge/Flask-Web%20App-000000?style=for-the-badge&logo=flask&logoColor=white" alt="Flask">
    <img src="https://img.shields.io/badge/yt--dlp-Integrated-FF6B57?style=for-the-badge" alt="yt-dlp">
    <img src="https://img.shields.io/badge/spotDL-Integrated-1DB954?style=for-the-badge" alt="spotDL">
  </p>
  <p>
    <img src="https://img.shields.io/badge/gallery--dl-Integrated-8B5CF6?style=flat-square" alt="gallery-dl">
    <img src="https://img.shields.io/badge/License-MIT-blue?style=flat-square" alt="MIT License">
    <img src="https://img.shields.io/badge/Contributions-Welcome-22C55E?style=flat-square" alt="Contributions welcome">
    <img src="https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey?style=flat-square" alt="Platforms">
  </p>

  <p>
    <a href="#-features">Features</a> ·
    <a href="#-preview">Preview</a> ·
    <a href="#-installation">Installation</a> ·
    <a href="#-usage">Usage</a> ·
    <a href="#-troubleshooting">Troubleshooting</a> ·
    <a href="#-contributing">Contributing</a>
  </p>

  <sub>One interface. Multiple media tools. Zero unnecessary complexity.</sub>

</div>

---

## 📑 Table of Contents

- [About](#-about)
- [Features](#-features)
- [Preview](#-preview)
- [How It Works](#-how-it-works)
- [Installation](#-installation)
- [Usage](#-usage)
- [Configuration](#-configuration)
- [Troubleshooting](#-troubleshooting)
- [Built With](#-built-with)
- [Contributing](#-contributing)
- [Disclaimer](#-disclaimer)
- [License](#-license)

---

## 🌌 About

**GRAB** is a local web application that brings several media tools together in one simple interface.

Built with Python and Flask, GRAB helps you process supported media links, download videos, extract audio, archive playlists, collect images and handle Spotify links through its supported integrations.

Instead of switching between separate command-line tools, GRAB gives you one place to manage your media tasks.

### Why GRAB?

- **Simple workflow** — paste a link, review the available options and start.
- **Multiple media tools** — video, audio, playlists, Spotify and images.
- **Media preview** — inspect available information before starting a download.
- **Local application** — run the web interface on your own computer.
- **Modern design** — a visual interface with glass-inspired styling and animated elements.

## ✨ Features

| Feature | Description |
|:--|:--|
| 🎬 **Video downloads** | Download supported videos in MP4, with quality options depending on the source. |
| 🎵 **Audio extraction** | Extract audio and save it as MP3. |
| 📚 **Playlist archiving** | Process supported playlists and organize downloaded files into ZIP archives. |
| 🟢 **Spotify support** | Process Spotify links through spotDL, which searches for matching tracks on YouTube. |
| 🖼️ **Image collection** | Download images from supported sources using gallery-dl. |
| 📊 **Media information** | Preview available media details, such as title, thumbnail, duration, views, formats and estimated size when provided by the source. |
| 🎨 **Modern interface** | Glass-inspired visuals, animated background and an optional custom cursor. |

> **Note:** Available websites, formats, metadata and quality options depend on the source and the capabilities of the integrated tools.

## 🖥️ Preview

<div align="center">
  <img src="docs/apercu.png" alt="GRAB application interface preview" width="100%">
  <sub>GRAB application interface</sub>
</div>

## 🔄 How It Works

1. **Paste** — enter a supported media URL.
2. **Preview** — review the information and available formats when supported.
3. **Choose** — select the format, quality or download mode offered by the interface.
4. **Process** — let GRAB handle the request.
5. **Access** — retrieve the resulting file from the configured download location.

---

## 🚀 Installation

### Requirements

Before installing GRAB, make sure you have:

| Requirement | Purpose |
|:--|:--|
| **Python 3** | Runs the application |
| **FFmpeg** | Media conversion and processing |
| **Git** | Clones the repository |

### 1. Clone the repository

```bash
git clone https://github.com/fidel-dev666/Grab-downloader.git
cd Grab-downloader
```

### 2. Create a virtual environment

**Windows (PowerShell)**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell prevents activation, you can use Command Prompt instead:

```bat
.venv\Scripts\activate.bat
```

**Linux / macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start GRAB

```bash
python app.py
```

### 5. Open the web interface

Open your browser and visit:

```text
http://127.0.0.1:5000
```

<div align="center">

**⚡ GRAB is ready.**

</div>

---

## 📖 Usage

The usual workflow is:

- Open GRAB in your browser.
- Paste a supported URL into the application.
- Review the media information and available options.
- Choose the output format or download mode.
- Start processing and retrieve the resulting file.

The options shown in the interface may vary depending on the source URL.

## ⚙️ Configuration

### Spotify integration (optional)

GRAB supports Spotify links through spotDL. Depending on your spotDL setup, Spotify API credentials may be configured using environment variables:

```env
SPOTIFY_CLIENT_ID=your_client_id
SPOTIFY_CLIENT_SECRET=your_client_secret
```

Keep credentials private. Do not paste API keys into issues, commits or public screenshots, and never commit a file containing real secrets.

---

## 🛠️ Troubleshooting

<details>
  <summary><strong>❌ A media link is not working</strong></summary>

  Some websites update their systems, which can temporarily affect extractors.

  Update the relevant tools:

  ```bash
  pip install -U yt-dlp spotdl gallery-dl
  ```

  Then restart GRAB and try again. Also check that the URL is supported by the tool handling it.

</details>

<details>
  <summary><strong>❌ FFmpeg is missing or not detected</strong></summary>

  Make sure FFmpeg is installed and available through your system's `PATH`.

  After installing or changing your `PATH`, restart your terminal and launch GRAB again.

</details>

<details>
  <summary><strong>❌ Spotify processing is failing</strong></summary>

  Check that:

  - The Spotify URL is valid.
  - spotDL is installed in the active Python environment.
  - Any configured Spotify API credentials are correct.
  - The matching track can be found by spotDL.

</details>

<details>
  <summary><strong>❌ Python dependencies are missing</strong></summary>

  Make sure your virtual environment is activated, then reinstall the project dependencies:

  ```bash
  pip install -r requirements.txt
  ```

</details>

<details>
  <summary><strong>❌ The local page does not open</strong></summary>

  Confirm that the application started without an error and that the terminal shows the local address. If the default port is already in use, check the Flask configuration in the project before changing it.

</details>

---

## 🧱 Built With

GRAB brings together these open-source projects:

| Technology | Role | Project |
|:--|:--|:--|
| **Python** | Core programming language | [python.org](https://www.python.org/) |
| **Flask** | Local web application framework | [flask.palletsprojects.com](https://flask.palletsprojects.com/) |
| **yt-dlp** | Video and audio extraction | [GitHub](https://github.com/yt-dlp/yt-dlp) |
| **spotDL** | Spotify link processing | [GitHub](https://github.com/spotDL/spotify-downloader) |
| **gallery-dl** | Image collection | [GitHub](https://github.com/mikf/gallery-dl) |
| **FFmpeg** | Media processing | [ffmpeg.org](https://ffmpeg.org/) |

---

## 🤝 Contributing

Contributions, bug reports and feature suggestions are welcome!

To contribute:

1. Fork the repository.
2. Create a branch for your changes.
3. Make and test your changes.
4. Commit your work with a clear message.
5. Open a Pull Request describing what you changed.

Found a bug? [Open an issue](https://github.com/fidel-dev666/Grab-downloader/issues).

Have an idea? Share it through the repository's Issues page.

---

## ⚖️ Disclaimer

GRAB is intended for lawful and authorized use.

- Only download content you own or have permission to download.
- Respect copyright, intellectual property rights and applicable laws.
- Follow the terms of service of the websites and platforms you use.
- You are responsible for how you use this software.

The project is provided as-is, without guarantees regarding the availability of third-party services or media sources.

---

## 📄 License

This project is distributed under the **MIT License**. See the [`LICENSE`](LICENSE) file for details.

---

<div align="center">

  <h2>⚡ GRAB</h2>
  <strong>DROP A LINK. GET YOUR MEDIA.</strong>

  <br><br>

  Made with ❤️ by <a href="https://github.com/fidel-dev666">fidel-dev666</a>

  <br>

  ⭐ If GRAB is useful to you, consider giving the repository a star!

  <br>

  <sub>Simple by design. Powerful by nature.</sub>

</div>

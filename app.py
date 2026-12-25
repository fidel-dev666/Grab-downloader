import os
import shutil
import subprocess
import sys
import tempfile

from flask import Flask, request, jsonify, render_template, send_file
import yt_dlp

app = Flask(__name__)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "downloads")
os.makedirs(OUT, exist_ok=True)


def options(data, outtmpl):
    q = int(data.get("quality") or 1080)
    opts = {"outtmpl": outtmpl, "quiet": True}
    if data.get("format") == "mp3":
        opts["format"] = "bestaudio/best"
        opts["postprocessors"] = [{"key": "FFmpegExtractAudio", "preferredcodec": "mp3", "preferredquality": "192"}]
    else:
        opts["format"] = f"bv*[height<={q}]+ba/b[height<={q}]/best"
        opts["merge_output_format"] = "mp4"
        opts["postprocessors"] = [{"key": "FFmpegVideoRemuxer", "preferedformat": "mp4"}]
    return opts


@app.route("/")
def index():
    return render_template("index.html")


def size_of(f, duration):
    return f.get("filesize") or f.get("filesize_approx") or (f.get("tbr") or 0) * 125 * (duration or 0)


def sizes(d, heights):
    formats, duration = d.get("formats", []), d.get("duration")
    audio = max((size_of(f, duration) for f in formats
                 if f.get("vcodec") == "none" and f.get("acodec") != "none"), default=0)
    out = {}
    for h in heights:
        videos = [f for f in formats if f.get("height") == h and f.get("vcodec") != "none"]
        if not videos:
            continue
        best = max(videos, key=lambda f: f.get("tbr") or 0)
        total = size_of(best, duration)
        if total and best.get("acodec") == "none":
            total += audio
        out[h] = int(total)
    return out


@app.route("/info", methods=["POST"])
def info():
    url = request.json.get("url", "")
    try:
        with yt_dlp.YoutubeDL({"quiet": True, "noplaylist": True, "extract_flat": "in_playlist"}) as y:
            d = y.extract_info(url, download=False)
        heights = sorted({f["height"] for f in d.get("formats", []) if f.get("height")}, reverse=True)
        return jsonify(
            title=d.get("title"),
            thumb=d.get("thumbnail") or (d.get("thumbnails") or [{}])[-1].get("url"),
            duration=d.get("duration"),
            views=d.get("view_count"),
            creator=d.get("uploader") or d.get("channel"),
            source=d.get("extractor_key"),
            heights=heights,
            sizes=sizes(d, heights),
        )
    except Exception as e:
        return jsonify(error=str(e)), 400


@app.route("/download", methods=["POST"])
def download():
    data = request.json
    try:
        folder = tempfile.mkdtemp(dir=OUT)
        opts = options(data, os.path.join(folder, "%(title).80s.%(ext)s"))
        opts["noplaylist"] = True
        with yt_dlp.YoutubeDL(opts) as y:
            y.download([data.get("url", "")])
        ext = ".mp3" if data.get("format") == "mp3" else ".mp4"
        files = [f for f in os.listdir(folder) if f.endswith(ext)]
        return send_file(os.path.join(folder, files[0]), as_attachment=True)
    except Exception as e:
        return jsonify(error=str(e)), 400


@app.route("/playlist", methods=["POST"])
def playlist():
    data = request.json
    try:
        folder = tempfile.mkdtemp(dir=OUT)
        opts = options(data, os.path.join(folder, "%(playlist_index)03d - %(title).80s.%(ext)s"))
        opts["ignoreerrors"] = True
        opts["yes_playlist"] = True
        with yt_dlp.YoutubeDL(opts) as y:
            y.download([data.get("url", "")])
        if not os.listdir(folder):
            return jsonify(error="Aucune vidéo téléchargée"), 400
        return send_file(shutil.make_archive(folder, "zip", folder), as_attachment=True)
    except Exception as e:
        return jsonify(error=str(e)), 400


@app.route("/spotify", methods=["POST"])
def spotify():
    url = request.json.get("url", "").strip()
    if not url.startswith("https://open.spotify.com/"):
        return jsonify(error="Lien Spotify invalide"), 400
    folder = tempfile.mkdtemp(dir=OUT)
    cmd = [sys.executable, "-m", "spotdl", "download", url,
           "--output", os.path.join(folder, "{artists} - {title}.{output-ext}")]
    cid, secret = os.getenv("SPOTIFY_CLIENT_ID"), os.getenv("SPOTIFY_CLIENT_SECRET")
    if cid and secret:
        cmd += ["--client-id", cid, "--client-secret", secret]
    try:
        subprocess.run(cmd, check=True, timeout=1800)
    except (subprocess.SubprocessError, OSError) as e:
        return jsonify(error=str(e)), 400
    if not os.listdir(folder):
        return jsonify(error="Aucun morceau téléchargé"), 400
    return send_file(shutil.make_archive(folder, "zip", folder), as_attachment=True)


@app.route("/images", methods=["POST"])
def images():
    url = request.json.get("url", "").strip()
    if not url.startswith(("http://", "https://")):
        return jsonify(error="Lien invalide"), 400
    folder = tempfile.mkdtemp(dir=OUT)
    try:
        subprocess.run([sys.executable, "-m", "gallery_dl", "-D", folder, url], check=True, timeout=1800)
    except (subprocess.SubprocessError, OSError) as e:
        return jsonify(error=str(e)), 400
    if not os.listdir(folder):
        return jsonify(error="Aucune image trouvée"), 400
    return send_file(shutil.make_archive(folder, "zip", folder), as_attachment=True)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)

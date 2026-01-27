from flask import Flask, request, render_template_string, send_from_directory
import os
import subprocess

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
AUDIO_FOLDER = "audio"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(AUDIO_FOLDER, exist_ok=True)

HOME_HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Video to Audio Converter</title>
    <style>
        body {
            background: linear-gradient(120deg, #667eea, #764ba2);
            font-family: Arial, sans-serif;
            height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            color: #333;
        }
        .card {
            background: white;
            padding: 30px;
            width: 350px;
            border-radius: 12px;
            box-shadow: 0 15px 30px rgba(0,0,0,0.2);
            text-align: center;
        }
        h2 {
            margin-bottom: 20px;
        }
        input[type=file] {
            margin: 15px 0;
        }
        button {
            background: #667eea;
            color: white;
            border: none;
            padding: 10px 20px;
            border-radius: 6px;
            cursor: pointer;
            font-size: 15px;
        }
        button:hover {
            background: #5563d6;
        }
        .footer {
            margin-top: 15px;
            font-size: 12px;
            color: #777;
        }
    </style>
</head>
<body>
    <div class="card">
        <h2>🎬 Video to Audio</h2>
        <p>Upload a video and get MP3 audio</p>
        <form action="/upload" method="post" enctype="multipart/form-data">
            <input type="file" name="video" required>
            <br><br>
            <button type="submit">Convert</button>
        </form>
        <div class="footer">Powered by Flask + FFmpeg</div>
    </div>
</body>
</html>
"""

RESULT_HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Download Audio</title>
    <style>
        body {
            background: linear-gradient(120deg, #43cea2, #185a9d);
            font-family: Arial, sans-serif;
            height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
        }
        .card {
            background: white;
            padding: 30px;
            width: 350px;
            border-radius: 12px;
            text-align: center;
            box-shadow: 0 15px 30px rgba(0,0,0,0.2);
        }
        button {
            background: #43cea2;
            color: white;
            border: none;
            padding: 10px 20px;
            border-radius: 6px;
            cursor: pointer;
            font-size: 15px;
        }
        button:hover {
            background: #36b08c;
        }
        a {
            text-decoration: none;
            display: block;
            margin-top: 15px;
            color: #185a9d;
        }
    </style>
</head>
<body>
    <div class="card">
        <h2>✅ Conversion Done</h2>
        <p>{{ filename }}</p>
        <a href="/download/{{ filename }}">
            <button>⬇️ Download MP3</button>
        </a>
        <a href="/">Convert another video</a>
    </div>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HOME_HTML)

@app.route("/upload", methods=["POST"])
def upload_video():
    video = request.files["video"]
    video_path = os.path.join(UPLOAD_FOLDER, video.filename)
    video.save(video_path)

    audio_name = os.path.splitext(video.filename)[0] + ".mp3"
    audio_path = os.path.join(AUDIO_FOLDER, audio_name)

    subprocess.run([
        "ffmpeg", "-y",
        "-i", video_path,
        audio_path
    ], check=True)

    return render_template_string(RESULT_HTML, filename=audio_name)

@app.route("/download/<filename>")
def download_audio(filename):
    return send_from_directory(AUDIO_FOLDER, filename, as_attachment=True)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

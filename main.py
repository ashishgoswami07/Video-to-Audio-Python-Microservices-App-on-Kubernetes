from flask import Flask, request
import os
import subprocess

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
AUDIO_FOLDER = "audio"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(AUDIO_FOLDER, exist_ok=True)

# In Docker, ffmpeg is available directly
FFMPEG_PATH = "ffmpeg"


@app.route("/")
def home():
    return """
    <h2>Video to Audio Converter</h2>
    <form action="/upload" method="post" enctype="multipart/form-data">
        <input type="file" name="video" required>
        <br><br>
        <button type="submit">Upload & Convert</button>
    </form>
    """


@app.route("/upload", methods=["POST"])
def upload_video():
    video = request.files["video"]

    video_path = os.path.join(UPLOAD_FOLDER, video.filename)
    video.save(video_path)

    audio_name = os.path.splitext(video.filename)[0] + ".mp3"
    audio_path = os.path.join(AUDIO_FOLDER, audio_name)

    subprocess.run(
        ["ffmpeg", "-y", "-i", video_path, audio_path],
        check=True
    )

    return f"✅ Audio created successfully: {audio_name}"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

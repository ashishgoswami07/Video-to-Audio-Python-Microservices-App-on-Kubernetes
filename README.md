# Video-to-Audio-Python-Microservices-App-on-Kubernetes
Finally - 
# Video-to-Audio Python Microservices App on Kubernetes

A backend application that converts video files into audio (MP3) using Python, Flask, and FFmpeg.  
Designed as a learning project with a clear path toward Docker and Kubernetes-based microservices.

---

## Architecture
Client → Flask Backend → FFmpeg → MP3 Output
| |
uploads/ audio/

---

## Features

- Video upload via browser
- Server-side video storage
- Audio extraction using FFmpeg
- MP3 generation
- Clean GitHub-ready structure

---

## Tech Stack

Python | Flask | FFmpeg | Git | Docker & Kubernetes (Planned)

---

## Project Structure

main.py
uploads/ (git ignored)
audio/ (git ignored)
.gitignore
README.md

---

## Run Locally

```bash
git clone https://github.com/ashishgoswami07/Video-to-Audio-Python-Microservices-App-on-Kubernetes.git
cd Video-to-Audio-Python-Microservices-App-on-Kubernetes
python -m pip install flask
python main.py
http://127.0.0.1:5000
Notes

Video must contain an audio stream

Flask dev server is used

Media files are excluded from GitHub

Author

Ashish Goswami
B.Tech CSE Student



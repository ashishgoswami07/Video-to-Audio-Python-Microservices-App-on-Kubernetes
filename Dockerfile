FROM python:3.14-slim

WORKDIR /app

RUN apt-get update && apt-get install -y ffmpeg

COPY main.py .

RUN pip install flask

EXPOSE 5000

CMD ["python", "main.py"]

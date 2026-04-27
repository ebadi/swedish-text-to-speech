# Use a modern Python base
FROM python:3.12-slim-bookworm

# Install system dependencies
RUN apt-get update && apt-get install -y \
    libsndfile1 \
    espeak-ng \
    wget \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Install updated Python requirements
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Download KBLab's Swedish NST and RixVox model files
RUN mkdir -p /app/models && \
    wget -O /app/models/sv_SE-nst-medium.onnx https://huggingface.co/rhasspy/piper-voices/resolve/main/sv/sv_SE/nst/medium/sv_SE-nst-medium.onnx && \
    wget -O /app/models/sv_SE-nst-medium.onnx.json https://huggingface.co/rhasspy/piper-voices/resolve/main/sv/sv_SE/nst/medium/sv_SE-nst-medium.onnx.json

COPY app.py .

ENTRYPOINT ["python", "app.py"]
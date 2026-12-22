FROM node:22-bookworm-slim AS node
FROM python:3.11-slim-bookworm

COPY --from=node /usr/local/bin/node /usr/local/bin/node
RUN apt-get update \
    && apt-get install -y --no-install-recommends ffmpeg git gcc libc6-dev libstdc++6 \
    && rm -rf /var/lib/apt/lists/* \
    && node --version && ffmpeg -version && ffprobe -version

WORKDIR /app
COPY requirements.txt ./
RUN python -m pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["bash", "start"]

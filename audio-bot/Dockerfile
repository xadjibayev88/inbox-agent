FROM python:3.13-alpine
RUN apk add --no-cache ffmpeg && pip install --no-cache-dir yt-dlp
WORKDIR /app
COPY bot.py .
USER nobody
CMD ["python", "-u", "bot.py"]

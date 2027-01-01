FROM python:3.13-alpine
RUN apk add --no-cache ffmpeg
WORKDIR /app
COPY bot.py .
USER nobody
CMD ["python", "-u", "bot.py"]

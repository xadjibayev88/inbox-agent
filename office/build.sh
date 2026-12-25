#!/usr/bin/env bash
# bash office/build.sh <id> preview|final
# preview: 12 kadrlik kontakt varaq (sheet.jpg). final: video.mp4 (30 fps, ovoz bilan, ≤ 18 MB).
# kino.json bo'lsa — 3D studiya (office/kino/QOLLANMA.md), bo'lmasa — eski usul (scene.html).
set -euo pipefail
id=$1; mode=${2:-final}
job=office/jobs/$id; kino=""; [ -f "$job/kino.json" ] && kino=1
if [ -n "$kino" ]; then
  python3 office/kino/tekshir.py "$job"  # xato bo'lsa shu yerda to'xtaydi; cues.json ni o'zi yozadi
  ls "$job"/qism/*.mp4 >/dev/null 2>&1 || [ -d "${KINO_MODULES:-office/kino/node_modules}/three" ] || (cd office/kino && npm ci --silent --no-audit --no-fund && npx playwright install --with-deps --only-shell chromium >/dev/null)
fi
app=$(python3 -c "import json;print(json.load(open('$job/job.json'))['app'])")
repo=apps/$([ "$app" = gotopic ] && echo gotopic || echo Salut)  # safar: sfx Salut'dan (safar-ai'da media/ yo'q)
dur=$(python3 -c "import json;print(json.load(open('$job/cues.json'))['duration'])")
if [ "$mode" = preview ]; then
  rm -rf "$job/preview"
  if [ -n "$kino" ]; then node office/kino/render.mjs "$job" "$job/preview" --rasm 12
  else node office/render.cjs "$job/scene.html" "$job/preview" "$dur" 30 12; fi
  ffmpeg -hide_banner -v error -y -framerate 1 -i "$job/preview/%05d.jpg" \
    -vf "scale=360:-1,tile=6x2:padding=8:color=white" -frames:v 1 "$job/sheet.jpg"
  echo "Kontakt varaq: $job/sheet.jpg"
  exit 0
fi
tmp=$(mktemp -d)
if [ -n "$kino" ]; then
  if ls "$job"/qism/*.mp4 >/dev/null 2>&1; then  # parallel ishlar chizgan bo'laklar (kino.yml, office.yml)
    for f in "$job"/qism/*.mp4; do echo "file '$PWD/$f'"; done > "$tmp/r.txt"; ffmpeg -hide_banner -v error -y -f concat -safe 0 -i "$tmp/r.txt" -c copy "$tmp/kino.mp4"
  else node office/kino/render.mjs "$job" "$tmp/kino.mp4"; fi
  bor=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$tmp/kino.mp4")
  python3 -c "import sys; sys.exit(0 if float('$bor') >= float('$dur') - 0.2 else 1)" || { echo "Video chala: $bor s, kerak $dur s (bo'lak yetishmayapti)"; exit 1; }
  kadr=(-i "$tmp/kino.mp4")
else node office/render.cjs "$job/scene.html" "$tmp/frames" "$dur" 30; kadr=(-framerate 30 -i "$tmp/frames/%05d.jpg"); fi
python3 office/mix.py "$job/cues.json" "$repo/media/sfx" "$tmp/bed.wav"
if [ -f "$job/voice.mp3" ]; then  # ElevenLabs ovozi (Yusufxon): musiqa ovoz ostida pasayadi
  ffmpeg -hide_banner -v error -y -i "$tmp/bed.wav" -i "$job/voice.mp3" -filter_complex \
    "[1:a]adelay=100|100,aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-15:TP=-1.5:LRA=7,asplit=2[v][vk];[0:a][vk]sidechaincompress=threshold=0.05:ratio=6:attack=20:release=300[bd];[bd][v]amix=inputs=2:normalize=0,alimiter=limit=0.95" \
    -ar 48000 "$tmp/audio.wav"
else
  mv "$tmp/bed.wav" "$tmp/audio.wav"
fi
ffmpeg -hide_banner -v error -y "${kadr[@]}" -i "$tmp/audio.wav" -map 0:v -map 1:a \
  -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -profile:v high -r 30 \
  -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
  -c:a aac -b:a 192k -ar 48000 -movflags +faststart -t "$dur" "$job/video.mp4"
size=$(stat -c %s "$job/video.mp4")
if [ "$size" -gt 18000000 ]; then  # jsDelivr va Telegram URL chegarasi
  kbps=$(( 18000000 * 8 / 1000 * 9 / 10 / ${dur%.*} - 192 ))
  ffmpeg -hide_banner -v error -y -i "$job/video.mp4" -c:v libx264 -b:v ${kbps}k -maxrate ${kbps}k \
    -bufsize $((kbps*2))k -pix_fmt yuv420p -c:a copy -movflags +faststart "$tmp/small.mp4"
  mv "$tmp/small.mp4" "$job/video.mp4"
fi
rm -rf "$tmp"
ffprobe -v error -show_entries format=duration,size -of default=nw=1 "$job/video.mp4"

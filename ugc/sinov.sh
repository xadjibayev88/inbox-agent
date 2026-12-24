#!/usr/bin/env bash
# Sun'iy sinov klipi: NASA portreti (jamoat mulki, scikit-image to'plamidan) + espeak ovozlari. Egasining videosi sinovda ishlatilmaydi.
set -euo pipefail
d=work/ugc/in; t=$(mktemp -d); mkdir -p "$d"
pip download -q --no-deps -d "$t" scikit-image==0.26.0; unzip -o -q -j "$t"/*.whl skimage/data/astronaut.png -d "$t"
i=0; say() { i=$((i+1)); espeak-ng -v "$1" -s 150 -w "$t/$(printf %02d $i).wav" "$2"; }
say en-us+m3 "My I E L T S exam is tomorrow and I have not studied at all."
say en-us+f4 "Tomorrow? Are you serious? You had three months, my friend."
say en-us+m3 "I asked my girlfriend for help. She said, choose me or I E L T S."
say en-us+f4 "Easy. Choose I E L T S. Love can wait, the exam cannot."
say en-us+m3 "So I opened GoPrep and started talking with Preppy out loud."
say en-us+f4 "Stop saying very good. Say outstanding. Now answer again, faster."
say en-us+m3 "It checked my speaking answer in ten seconds. My teacher needs a week."
say en-us+f4 "Your grammar is weak, but your excuses are band nine."
say en-us+m3 "Honestly, I was offended. Then I practiced for two hours."
say en-us+f4 "Good. Come back tomorrow, or I will call your mother."
say en-us+m3 "If you are preparing for I E L T S, try Preppy on goprep dot g g."
for f in "$t"/*.wav; do ffmpeg -v error -y -i "$f" -af "aresample=48000,adelay=250|250,apad=pad_dur=0.6" -ac 1 "${f%.wav}.p.wav"; echo "file '${f%.wav}.p.wav'" >> "$t/l.txt"; done
ffmpeg -v error -y -f concat -safe 0 -i "$t/l.txt" "$t/a.wav"
ffmpeg -v error -y -loop 1 -i "$t/astronaut.png" -i "$t/a.wav" -shortest -vf "scale=1920:1920,crop=1080:1920:'420+60*sin(t)':0,fps=30,format=yuv420p" -c:v libx264 -preset veryfast -crf 18 -c:a aac "$d/0.mp4"
printf 'YANGI VIDEO.\nEgasining gapi: 2 ta reel yasang.\n' > work/ugc/topshiriq.md
ffprobe -v error -show_entries format=duration -of csv=p=0 "$d/0.mp4"

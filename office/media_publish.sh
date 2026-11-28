#!/usr/bin/env bash
# Tayyor videolarni ochiq havolaga qo'yadi (media branch, oxirgi 7 kun), navbatga yozadi va egasiga yuboradi.
# bash office/media_publish.sh <mp4_papka>     (GH_TOKEN va GITHUB_REPOSITORY kerak; ofis va studiya ishlatadi)
set -euo pipefail
src=$(cd "$1" && pwd); repo=$GITHUB_REPOSITORY; ws=$(pwd)
ls "$src"/*.mp4 >/dev/null 2>&1 || { echo "Video yo'q"; exit 0; }
rm -rf /tmp/media && mkdir /tmp/media && cd /tmp/media
git init -q -b media && git config user.name "ofis-nashr" && git config user.email "inbox-agent@users.noreply.github.com"
if git fetch -q --depth 1 "https://x-access-token:$GH_TOKEN@github.com/$repo.git" media 2>/dev/null; then git checkout -q FETCH_HEAD -- . ; fi
cutoff=$(date -u -d '7 days ago' +%Y%m%d)
for f in *.mp4; do [ -e "$f" ] || continue; d=$(echo "$f" | cut -c1-8); [ "$d" -ge "$cutoff" ] 2>/dev/null || rm -f "$f"; done
cp "$src"/*.mp4 .
git add -A && git commit -q -m "media: oxirgi 7 kun videolari"
git push -q -f "https://x-access-token:$GH_TOKEN@github.com/$repo.git" HEAD:media
sha=$(git rev-parse HEAD)
cd "$ws"
for f in "$src"/*.mp4; do
  id=$(basename "$f" .mp4)
  python3 office/tools.py ready "$id" "https://cdn.jsdelivr.net/gh/$repo@$sha/$id.mp4" "https://raw.githubusercontent.com/$repo/media/$id.mp4"
done
git config user.name "ofis-nashr"; git config user.email "inbox-agent@users.noreply.github.com"
git add office/ready
git diff --cached --quiet || git commit -q -m "ofis: tayyor videolar navbatga [skip ci]"
for i in 1 2 3 4; do git pull -q --rebase && git push -q && break; sleep $((i*5)); done
for f in "$src"/*.mp4; do
  id=$(basename "$f" .mp4)
  python3 office/tools.py video "$f" "🎬 $id tayyor. Tavsiya qilingan vaqt: $(python3 office/tools.py when "$id") (Toshkent). Tavsif keyingi xabarda — nusxalab joylang."
  python3 office/tools.py say ofis "office/jobs/$id/caption.txt" || true
done

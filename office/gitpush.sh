#!/usr/bin/env bash
# Commit'larni ishonchli push qiladi: claude-code-action ishdan keyin git ruxsatlarini o'zgartirib ketadi
# ("could not read Password"), shuning uchun remote'ni GH_TOKEN bilan qayta sozlaymiz. 4 marta urinadi.
set -uo pipefail
: "${GH_TOKEN:?GH_TOKEN kerak}"
git config --local --unset-all credential.helper 2>/dev/null || true
git config --local --unset-all http.https://github.com/.extraheader 2>/dev/null || true
git remote set-url origin "https://x-access-token:${GH_TOKEN}@github.com/${GITHUB_REPOSITORY}.git"
for i in 1 2 3 4; do
  git pull -q --rebase && git push -q && exit 0
  sleep $((i * 5))
done
echo "push bo'lmadi" >&2
exit 1

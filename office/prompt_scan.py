"""prompt-motion.com dagi yangi promptlarni topadi (kutubxonada yo'qlarini).

python3 office/prompt_scan.py <kutubxona_prompts.json> <chiqish.json> [maks=15]
Sayt Python'ning standart User-Agent'ini bloklaydi, shuning uchun curl UA ishlatiladi.
"""
import html
import json
import re
import sys
import time

import requests

UA = {"User-Agent": "curl/8.5.0", "Accept": "*/*"}
BASE = "https://prompt-motion.com"


def page(slug: str) -> dict:
    t = requests.get(f"{BASE}/{slug}", headers=UA, timeout=30).text
    title = html.unescape(re.search(r"<title>(.*?)</title>", t).group(1)).replace(" · Prompt Motion", "")
    x = re.sub(r"<script.*?</script>", "", t, flags=re.S)
    lines = [l.strip() for l in html.unescape(re.sub(r"<[^>]+>", "\n", x)).split("\n") if l.strip()]
    prompt = ""
    if "Copy" in lines:
        i = j = lines.index("Copy") + 1
        while j < len(lines) and not lines[j].startswith("This prompt was") and lines[j] != "Model":
            j += 1
        prompt = "\n".join(lines[i:j])
    return {"slug": slug, "title": title, "url": f"{BASE}/{slug}", "prompt": prompt}


def main() -> int:
    known_path, out_path = sys.argv[1], sys.argv[2]
    limit = int(sys.argv[3]) if len(sys.argv) > 3 else 15
    known = {p["slug"] for p in json.load(open(known_path, encoding="utf-8"))}
    idx = requests.get(BASE, headers=UA, timeout=30).text
    slugs = sorted(set(re.findall(r'href="/([a-z0-9-]+-[0-9a-f]{6})"', idx)) - known)
    new = []
    for s in slugs[:limit]:
        try:
            new.append(page(s))
        except Exception as e:  # noqa: BLE001
            print(f"{s}: {e}", file=sys.stderr)
        time.sleep(0.5)
    json.dump(new, open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"Yangi prompt: {len(slugs)} ta, o'qildi: {len(new)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

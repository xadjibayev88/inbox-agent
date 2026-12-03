"""Ilova ekran yozuvi (telefon maketi) + ovoz + karaoke subtitr + nishonlar → scene.html.
python3 office/lib/phone_reel.py <JOB_papka> <config.json>
config: {hook_html, ph0, phn, end_t, duration, key, badges:[{text,style,a,b}], zooms:[{a,b,scale,origin}], end:{title,sub,ask}}
Ovoz so'zlari voice.words.json dan (+0.10 s). Matn doimiy kattalashmaydi/qimirlamaydi (egasi talabi)."""
import json, sys
from pathlib import Path

job = Path(sys.argv[1]); cfg = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
words = json.loads((job / "voice.words.json").read_text(encoding="utf-8"))
vw = [[w["w"], round(w["a"] + 0.1, 3)] for w in words if w["w"] not in ("—",)]
lines, cur = [], []
for i, (w, a) in enumerate(vw):
    cur.append(i)
    if len(cur) >= 4 or w[-1:] in ".?!," or w.endswith("..."):
        lines.append([cur[0], cur[-1] + 1]); cur = []
if cur: lines.append([cur[0], cur[-1] + 1])
badges = "".join(f'<div id="b{i}" class="badge" style="{b["style"]}">{b["text"]}</div>' for i, b in enumerate(cfg["badges"]))
html = (Path(__file__).parent / "phone_reel.html").read_text(encoding="utf-8")
html = html.replace("/*CFG*/", "const CFG = " + json.dumps({**cfg, "vw": vw, "lines": lines}, ensure_ascii=False) + ";")
html = html.replace("<!--HOOK-->", cfg["hook_html"]).replace("<!--BADGES-->", badges)
(job / "scene.html").write_text(html, encoding="utf-8")
print("scene.html", len(vw), "so'z", len(lines), "qator")

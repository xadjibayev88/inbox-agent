"""Joblardagi yangi darslarni miyaga qo'shadi (parallel joblar bitta faylni bir vaqtda tahrirlamasligi uchun).

python3 office/lessons.py   — office/jobs/*/lessons-video.md → brain/video-brain.md,
                              office/jobs/*/lessons-script.md → brain/script-brain.md («Darslar» bo'limi oxiriga).
Qo'shilgan fayl *.merged.md ga o'zgartiriladi. Har miyada «Darslar» bo'limida ko'pi bilan 25 ta dars qoladi (eskilari tushadi).
"""
import glob
import os
import re

TARGETS = {"lessons-video.md": "brain/video-brain.md", "lessons-script.md": "brain/script-brain.md"}
KEEP = 25


def merge(kind: str, brain: str) -> int:
    files = sorted(glob.glob(f"office/jobs/*/{kind}"))
    if not files or not os.path.exists(brain):
        return 0
    text = open(brain, encoding="utf-8").read()
    head, sep, lessons = text.partition("## Darslar")
    if not sep:
        head, sep, lessons = text.rstrip() + "\n\n", "## Darslar", "\n"
    items = [l for l in lessons.splitlines() if l.startswith("- ")]
    added = 0
    for f in files:
        jid = f.split("/")[2]
        for line in open(f, encoding="utf-8").read().splitlines():
            line = line.strip().lstrip("-• ").strip()
            if len(line) < 8:
                continue
            item = f"- {jid[:8]}: {line}"
            if not any(re.sub(r"^- \d{8}: ", "", i) == line for i in items):
                items.append(item)
                added += 1
        os.rename(f, f[:-3] + ".merged.md")
    items = items[-KEEP:]
    open(brain, "w", encoding="utf-8").write(head + sep + "\n" + "\n".join(items) + "\n")
    return added


if __name__ == "__main__":
    for kind, brain in TARGETS.items():
        print(f"{brain}: {merge(kind, brain)} ta yangi dars")

"""cues.json dan saundtrek: musiqa (zarbga mos, oxirida so'nadi) + SFX nuqtalari. ffmpeg bilan.
python3 office/mix.py <cues.json> <sfx_papka> <chiqish.wav>"""
import json
import subprocess
import sys
from pathlib import Path

BANNED = {"other/clash-royale-king-cry.mp3"}


def main() -> int:
    cues_path, sfx_dir, out = sys.argv[1], Path(sys.argv[2]), sys.argv[3]
    c = json.loads(Path(cues_path).read_text(encoding="utf-8"))
    dur = float(c["duration"])
    args, filters, labels = ["ffmpeg", "-y", "-hide_banner", "-v", "error"], [], []
    if c.get("music"):
        args += ["-ss", str(c.get("music_ss", 0)), "-stream_loop", "-1", "-i", str(sfx_dir / c["music"])]
        g = float(c.get("music_gain", 0.35))
        filters.append(f"[0:a]atrim=0:{dur},volume={g},afade=t=out:st={max(dur - 1.2, 0)}:d=1.2,"
                       f"aresample=48000,aformat=channel_layouts=stereo[m]")
        labels.append("[m]")
    for cue in c.get("cues", []):
        rel = cue["sfx"]
        if rel in BANNED or not (sfx_dir / rel).exists():
            print(f"o'tkazildi: {rel}", file=sys.stderr)
            continue
        idx = sum(1 for a in args if a == "-i")
        args += ["-i", str(sfx_dir / rel)]
        ms = int(float(cue["t"]) * 1000)
        filters.append(f"[{idx}:a]volume={float(cue.get('gain', 0.8))},aresample=48000,"
                       f"aformat=channel_layouts=stereo,adelay={ms}|{ms}[s{idx}]")
        labels.append(f"[s{idx}]")
    if not labels:
        args += ["-f", "lavfi", "-t", str(dur), "-i", "anullsrc=r=48000:cl=stereo", out]
        return subprocess.call(args)
    filters.append(f"{''.join(labels)}amix=inputs={len(labels)}:normalize=0,atrim=0:{dur},"
                   f"alimiter=limit=0.9[out]")
    args += ["-filter_complex", ";".join(filters), "-map", "[out]", "-ar", "48000", out]
    return subprocess.call(args)


if __name__ == "__main__":
    sys.exit(main())

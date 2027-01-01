"""Telefondan (Actions → «Video yasash (3D studiya)») kelgan qisqa ma'lumotdan ssenariy: python3 office/kino/telefondan.py <ID>
Muhit o'zgaruvchilari: ILOVA, ILMOQ, OST, SOZLAR («so'z=ma'no; so'z=ma'no»), IZOH, MUHIT, NAMUNA. Token sarflanmaydi (AI yo'q)."""
import json
import os
import sys
import zlib
from pathlib import Path

KINO = Path(__file__).resolve().parent
JOBS = KINO.parent / "jobs"
EKRAN = {"gotopic": ["yozish", "lugat", "topik", "darslar"], "voila": ["lugat", "mashq", "oyin", "darslar"], "safar": ["sozlar", "lugat", "gaplashish", "darslar"], "apexory": ["bozor", "signal"]}
SHIOR = {"gotopic": "Koreys tili — o'zbekcha", "voila": "Fransuz tili — o'zbekcha", "safar": "Chet elda ishlash uchun til", "apexory": "Avval reja, keyin savdo"}


def oqish(*matn: str) -> float:
    return 0.8 + 0.31 * sum(len(m.split()) for m in matn if m)


def ssenariy(e: dict) -> dict:
    app = e.get("ILOVA") or "gotopic"
    ilmoq, ost, izoh = (e.get(k, "").strip() for k in ("ILMOQ", "OST", "IZOH"))
    if not ilmoq:
        raise SystemExit("ILMOQ bo'sh: birinchi gapni yozing")
    juft = [tuple(x.strip() for x in q.split("=", 1)) for q in e.get("SOZLAR", "").replace("\n", ";").split(";") if "=" in q][:4]
    u = zlib.crc32((ilmoq + e.get("SOZLAR", "")).encode()) % 997
    q, t = [], 0.0

    def qosh(tur: str, davom: float, **k) -> dict:
        nonlocal t
        q.append({"tur": tur, "t": round(t, 2), **k})
        t += davom
        return q[-1]

    qosh("sarlavha", max(2.8, oqish(ilmoq, ost)), matn=ilmoq, **({"ost": ost} if ost else {}))
    if juft:
        a, b = juft[0]
        s = qosh("soz", max(4.6, oqish(a, b) + 2.6), xorij=a, mano=b)
        s["ochil"] = round(s["t"] + 2.3, 2)
    if len(juft) > 1:
        t0 = t
        qosh("royxat", 1.4 + 1.3 * len(juft) + 0.9, qolsin=True, qatorlar=[{"xorij": a, "mano": b, "t": round(t0 + 1.0 + i * 1.3, 2)} for i, (a, b) in enumerate(juft)])
    YOL = {"gotopic": ["Birinchi so'z", "Birinchi gap", "TOPIK"], "voila": ["Birinchi so'z", "Birinchi gap", "DELF"], "safar": ["Birinchi so'z", "Suhbat", "Ish suhbati"], "apexory": ["Kirish", "Stop", "Maqsad"]}[app]
    if app != "apexory" and u % 3 == 0:
        qosh("kayfiyat", 6.4, matn="5 daqiqa *doim bor*", holatlar=[{"ob": "kun", "matn": "Yo'lda"}, {"ob": "shom", "matn": "Ishdan keyin"}, {"ob": "tun", "matn": "Uxlashdan oldin"}])
    elif u % 3 == 1:
        qosh("yol", 5.2, matn="Reja *qadam-baqadam*" if app == "apexory" else "Har kuni *bitta qadam*", nuqtalar=[{"matn": m} for m in YOL])
    else:
        qosh("dasta", 5.0, matn="Avval nima *kerak?*" if app == "apexory" else "Nimadan *boshlaysiz?*", kartalar=["Foyda", "Stop", "Yelka"] if app == "apexory" else ["Grammatika", "So'zlar", "Yozuv"], tanla=1)
    if app == "apexory":
        qosh("sham", 4.6, matn="Reja *oldindan* bor", darajalar=[{"matn": "TP 1", "y": 0.86, "tur": "maqsad"}, {"matn": "Kirish", "y": 0.45}, {"matn": "Stop", "y": 0.1, "tur": "stop"}])
    elif len(juft) < 2:
        qosh("buyum", 3.2, nom=("olov", "kitob", "quloqchin", "nishon")[u % 4], matn="Har kuni *5 daqiqa*")
    if app == "apexory" or not juft:
        qosh("raqam", 3.4, **{"gotopic": {"son": 30000, "izoh": "so'zlik *lug'at*"}, "voila": {"son": 1616, "izoh": "so'z *ovozi bilan*"}, "safar": {"son": 6, "izoh": "ta til — *bitta ilovada*"}, "apexory": {"son": 3, "izoh": "ta TP — *har signalda*"}}[app])
    r = EKRAN[app]
    t0 = t
    qosh("telefon", 3.8, matn="Hammasi *ilovada*", rasm=[{"f": f"office/kino/ekran/{app}/{r[u % len(r)]}.jpg", "t": -1}, {"f": f"office/kino/ekran/{app}/{r[(u + 1) % len(r)]}.jpg", "t": round(t0 + 2.0, 2)}])
    if izoh:
        qosh("izoh", max(3.6, 2.2 + 0.06 * len(izoh)), matn="Izohga *yozing*", misol=izoh, javob="Zo'r!")
    qosh("logo", 3.2, shior=SHIOR[app])
    muhit = e.get("MUHIT") if e.get("MUHIT") in ("studio", "tun", "osmon") else ("studio", "osmon", "tun")[u % 3]
    return {"app": app, "muhit": muhit, "duration": round(t, 2), "urug": u, "rang": u % 5, "sahnalar": q}


def main() -> int:
    d = JOBS / sys.argv[1]
    d.mkdir(parents=True, exist_ok=True)
    n = os.environ.get("NAMUNA", "").strip()
    S = json.loads((KINO / "namuna" / f"{Path(n).name}.json").read_text(encoding="utf-8")) if n and n != "yoq" else ssenariy(dict(os.environ))
    (d / "kino.json").write_text(json.dumps(S, ensure_ascii=False, indent=1), encoding="utf-8")
    (d / "job.json").write_text(json.dumps({"id": sys.argv[1], "app": S["app"], "idea": "telefondan"}, ensure_ascii=False), encoding="utf-8")
    print(f"{S['app']} · {S['muhit']} · {S['duration']} s · {len(S['sahnalar'])} sahna")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

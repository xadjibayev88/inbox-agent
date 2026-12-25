"""3D studiya ssenariylari: tekshiruvchi, telefondan yig'uvchi va tovush nuqtalari."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

KINO = Path(__file__).resolve().parents[1] / "office/kino"
sys.path.insert(0, str(KINO))
import tekshir  # noqa: E402
import telefondan  # noqa: E402


def xatolar(S: dict) -> list[str]:
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "kino.json").write_text(json.dumps(S, ensure_ascii=False), encoding="utf-8")
        eski, tekshir.oxshash = tekshir.oxshash, lambda *_: []  # o'xshashlik alohida sinaladi
        try:
            return tekshir.tekshir(Path(d))[1]
        finally:
            tekshir.oxshash = eski


class Sinov(unittest.TestCase):
    def namuna(self, n="gotopic-savol"):
        return json.loads((KINO / "namuna" / f"{n}.json").read_text(encoding="utf-8"))

    def test_namunalar_toza(self):
        for p in (KINO / "namuna").glob("*.json"):
            self.assertEqual(xatolar(json.loads(p.read_text(encoding="utf-8"))), [], p.name)

    def test_xatolar_topiladi(self):
        S = self.namuna()
        S["sahnalar"][0]["matn"] = "Juda uzun ilmoq gapi bu ekranga hech qachon sig'maydi"
        S["sahnalar"][3]["rasm"] = "yoq.jpg"
        S["sahnalar"][1]["togri"] = 9
        S["sahnalar"][2]["mano"] = "漢字"
        x = " ".join(xatolar(S))
        for s in ("uzun", "rasm topilmadi", "javoblar 2–4", "shriftda yo'q"):
            self.assertIn(s, x)

    def test_telefondan_har_ilova(self):
        for app in tekshir.ILOVA:
            for soz in ("", "bir=uch", "a=b; c=d; e=f; g=h"):
                S = telefondan.ssenariy({"ILOVA": app, "ILMOQ": "Buni *bilasizmi?*", "OST": "sinab ko'ring", "SOZLAR": soz, "IZOH": "ha"})
                self.assertEqual(xatolar(S), [], f"{app} {soz!r}")

    def test_ovoz_vaqt_ichida(self):
        S = self.namuna()
        c = tekshir.ovoz(S, False)
        self.assertTrue(c["cues"] and all(0 <= q["t"] < S["duration"] for q in c["cues"]))
        self.assertFalse(any("clash-royale" in q["sfx"] for q in c["cues"]))

    def test_oxshash_rad_etiladi(self):
        with tempfile.TemporaryDirectory() as d:
            r = Path(d)
            for k in ("20260101-gotopic-1", "20260102-gotopic-1"):
                (r / "office/jobs" / k).mkdir(parents=True)
                (r / "office/jobs" / k / "kino.json").write_text(json.dumps(self.namuna()), encoding="utf-8")
            eski, tekshir.ROOT = tekshir.ROOT, r
            try:
                x = " ".join(tekshir.oxshash(r / "office/jobs/20260102-gotopic-1", self.namuna()))
            finally:
                tekshir.ROOT = eski
        self.assertIn("muhitida edi", x)
        self.assertIn("tartibi oldingi", x)


if __name__ == "__main__":
    unittest.main()

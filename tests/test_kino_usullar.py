"""Yangi sahna usullari (egasi 2027-01-01): namunalar toza, telefondan yasalgan har ssenariyda yangi usul bor, tekshiruvchi qoidani ushlaydi."""
import json
import sys
from pathlib import Path

import pytest

KINO = Path(__file__).resolve().parent.parent / "office/kino"
sys.path.insert(0, str(KINO))
import tekshir  # noqa: E402
import telefondan  # noqa: E402


def xatolar(S, papka):
    (papka / "kino.json").write_text(json.dumps(S, ensure_ascii=False), encoding="utf-8")
    return [e for e in tekshir.tekshir(papka)[1] if "oldingi" not in e and "oxirgi video" not in e]


@pytest.mark.parametrize("f", sorted((KINO / "namuna").glob("*.json")), ids=lambda f: f.stem)
def test_namuna(f, tmp_path):
    S = json.loads(f.read_text(encoding="utf-8"))
    assert xatolar(S, tmp_path) == []
    assert {s["tur"] for s in S["sahnalar"]} & set(tekshir.YANGI)


@pytest.mark.parametrize("app", list(tekshir.ILOVA))
def test_telefondan(app, tmp_path):
    for i in range(12):
        for soz in ("", "a=b", "salom=x; rahmat=y; kitob=z"):
            S = telefondan.ssenariy({"ILOVA": app, "ILMOQ": f"Bu nima {i}?", "SOZLAR": soz, "IZOH": "ha"})
            assert xatolar(S, tmp_path) == []
            assert {s["tur"] for s in S["sahnalar"]} & set(tekshir.YANGI)
            assert tekshir.ovoz(S, False)["cues"]


def test_yangi_usul_majburiy(tmp_path, monkeypatch):
    monkeypatch.setattr(tekshir, "ROOT", tmp_path)
    eski = tmp_path / "office/jobs/a"
    eski.mkdir(parents=True)
    (eski / "kino.json").write_text(json.dumps({"app": "gotopic", "sahnalar": [{"tur": "yol"}]}))
    job = tmp_path / "office/jobs/b"
    S = lambda *t: {"app": "gotopic", "sahnalar": [{"tur": x} for x in t]}  # noqa: E731
    assert "yangi usul yo'q" in tekshir.usul(job, S("sarlavha", "logo"))[0]
    assert "oldingi videoda ham" in tekshir.usul(job, S("yol", "logo"))[0]
    assert tekshir.usul(job, S("dasta", "logo")) == []


def test_notogri_maydon(tmp_path):
    S = {"app": "gotopic", "muhit": "tun", "duration": 20, "sahnalar": [{"tur": "kayfiyat", "t": 0, "holatlar": [{"ob": "qor", "matn": "a"}, {"ob": "kun", "matn": "b"}]}, {"tur": "dasta", "t": 5, "kartalar": ["a", "b"], "tanla": 4}, {"tur": "raqam", "t": 10, "son": 3}, {"tur": "logo", "t": 16}]}
    x = " ".join(xatolar(S, tmp_path))
    assert "ob noto'g'ri" in x and "kartalar 3–5" in x and "tanla" in x

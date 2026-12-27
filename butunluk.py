"""Dosya hash doğrulama ve klasör bütünlük izleme.

python butunluk.py dosya.iso [beklenen_hash]
python butunluk.py klasor      (ilk sefer referans kaydeder, sonra farkları gösterir)
"""
import hashlib
import json
from pathlib import Path

from ortak import baslat, sor, yaz


def ozet(yol, alg="sha256"):
    h = hashlib.new(alg)
    with open(yol, "rb") as f:
        while parca := f.read(1 << 20):
            h.update(parca)
    return h.hexdigest()


def izle(kok):
    kayit = Path(f"{kok.resolve().name}.801shanks.json").resolve()
    simdi = {p.relative_to(kok).as_posix(): ozet(p)
             for p in kok.rglob("*") if p.is_file() and p.resolve() != kayit}
    if not kayit.exists():
        kayit.write_text(json.dumps(simdi, indent=1), encoding="utf-8")
        return yaz("ok", f"Referans kaydedildi ({len(simdi)} dosya):", kayit)
    eski = json.loads(kayit.read_text(encoding="utf-8"))
    farklar = [("kotu", "DEĞİŞTİ", d) for d in eski.keys() & simdi.keys() if eski[d] != simdi[d]]
    farklar += [("uyari", "YENİ", d) for d in simdi.keys() - eski.keys()]
    farklar += [("uyari", "SİLİNDİ", d) for d in eski.keys() - simdi.keys()]
    for fark in sorted(farklar, key=lambda x: x[2]):
        yaz(*fark)
    if not farklar:
        yaz("ok", "Değişiklik yok")


def calistir(args):
    yol = Path(args[0] if args else sor("Dosya veya klasör yolu")).expanduser()
    if yol.is_dir():
        return izle(yol)
    beklenen = args[1] if len(args) > 1 else "" if args else sor("Beklenen hash (isteğe bağlı)")
    sonuc = {a: ozet(yol, a) for a in ("sha256", "sha512", "sha1")}
    for alg, h in sonuc.items():
        yaz("bilgi", alg.upper(), h)
    if beklenen:
        es = beklenen.strip().lower() in sonuc.values()
        yaz("ok" if es else "kotu", "DOĞRULANDI" if es else "EŞLEŞMİYOR")


if __name__ == "__main__":
    baslat(calistir)

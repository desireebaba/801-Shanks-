"""Unutulmuş anahtar ve parolaları bulur (2 MB üstü ve ikili dosyalar atlanır).

Kullanım: python sizinti.py proje_klasoru
"""
import os
import re

from ortak import baslat, sor, yaz

KALIPLAR = {
    "AWS anahtarı": r"AKIA[0-9A-Z]{16}",
    "Özel anahtar": r"BEGIN [A-Z ]*PRIVATE KEY",
    "GitHub token": r"gh[pousr]_\w{36}",
    "Google API anahtarı": r"AIza[\w-]{35}",
    "Slack token": r"xox[abpr]-[\w-]{10,}",
    "Stripe anahtarı": r"sk_live_[0-9A-Za-z]{20,}",
    "Telegram bot token": r"\b\d{8,10}:[\w-]{35}",
    "JWT": r"eyJ[\w-]+\.eyJ[\w-]+\.[\w-]+",
    "Gömülü parola/anahtar":
        r"(?i)(password|passwd|secret|api_?key|token)\w*[\"']?\s*[:=]\s*[\"'][^\"']{6,}",
}
ATLA = {".git", "node_modules", "__pycache__", "venv", ".venv"}


def dosyalar(yol):
    if os.path.isfile(yol):
        yield yol
    for kok, klasorler, adlar in os.walk(yol):
        klasorler[:] = [k for k in klasorler if k not in ATLA]
        yield from (os.path.join(kok, a) for a in adlar)


def calistir(args):
    yol = os.path.expanduser(args[0] if args else sor("Taranacak dosya veya klasör"))
    if not os.path.exists(yol):
        return yaz("kotu", "Bulunamadı:", yol)
    taranan = bulgu = 0
    for dosya in dosyalar(yol):
        try:
            if os.path.getsize(dosya) > 2_000_000:
                continue
            with open(dosya, encoding="utf-8") as f:
                satirlar = f.read().splitlines()
        except (OSError, UnicodeDecodeError):
            continue
        taranan += 1
        for no, satir in enumerate(satirlar, 1):
            for ad, kalip in KALIPLAR.items():
                if m := re.search(kalip, satir):
                    bulgu += 1
                    yaz("kotu", ad, f"{dosya}:{no}  {m[0][:8]}••••")
    yaz("uyari" if bulgu else "ok", f"{taranan} dosya tarandı, {bulgu} bulgu")


if __name__ == "__main__":
    baslat(calistir)

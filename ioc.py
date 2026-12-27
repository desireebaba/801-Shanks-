"""Metin veya rapordan tehdit göstergelerini (IOC) ayıklar."""
import re
from pathlib import Path

from ortak import baslat, sor, yaz

KALIPLAR = {
    "IPv4": r"\b(?:(?:25[0-5]|2[0-4]\d|1?\d?\d)\.){3}(?:25[0-5]|2[0-4]\d|1?\d?\d)\b",
    "URL": r"https?://[^\s\"'<>)]+",
    "E-posta": r"[\w.+-]+@[\w-]+\.[\w.-]*\w",
    "SHA-256": r"\b[a-fA-F0-9]{64}\b",
    "MD5": r"\b[a-fA-F0-9]{32}\b",
}


def calistir(args):
    yol = Path(args[0] if args else sor("Dosya yolu")).expanduser()
    metin = yol.read_text(errors="replace")
    toplam = 0
    for ad, kalip in KALIPLAR.items():
        bulunan = sorted(set(re.findall(kalip, metin)))
        toplam += len(bulunan)
        if bulunan:
            yaz("bilgi", f"{ad} ({len(bulunan)}):", "\n    " + "\n    ".join(bulunan[:50]))
    yaz("ok", f"Toplam {toplam} gösterge")


if __name__ == "__main__":
    baslat(calistir)

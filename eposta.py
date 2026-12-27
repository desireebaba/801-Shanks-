"""Kaydedilmiş bir e-postayı (.eml) sahtecilik izleri için inceler."""
import email
import re
from email.utils import parseaddr
from pathlib import Path

import oltalama
from ortak import baslat, sor, yaz


def calistir(args):
    yol = Path(args[0] if args else sor(".eml dosyası")).expanduser()
    mesaj = email.message_from_bytes(yol.read_bytes())

    def alan(baslik):
        return parseaddr(str(mesaj.get(baslik, "")))[1].rpartition("@")[2].lower()

    gonderen = alan("From")
    yaz("bilgi", "Gönderen alan adı:", gonderen or "?")
    for baslik in ("Reply-To", "Return-Path"):
        if alan(baslik) and alan(baslik) != gonderen:
            yaz("uyari", f"{baslik} farklı alan adı:", alan(baslik))
    sonuc = str(mesaj.get("Authentication-Results", ""))  # en üstteki: alıcı sunucu
    for ad in ("spf", "dkim", "dmarc"):
        r = re.search(ad + r"=(\w+)", sonuc, re.I)
        seviye = "uyari" if not r else "ok" if r[1].lower() == "pass" else "kotu"
        yaz(seviye, ad.upper() + ":", r[1] if r else "sonuç yok")
    govde = " ".join((p.get_payload(decode=True) or b"").decode(errors="replace")
                     for p in mesaj.walk() if p.get_content_maintype() == "text")
    for url in list(dict.fromkeys(re.findall(r"https?://[^\s\"'<>]+", govde)))[:5]:
        yaz("bilgi", "Bağlantı:", url)
        oltalama.incele(url)


if __name__ == "__main__":
    baslat(calistir)

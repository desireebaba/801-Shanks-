"""Parola analizi ve güçlü parola üretimi. Kullanım: python parola.py [uzunluk]"""
import getpass
import hashlib
import math
import re
import secrets
import string
import urllib.request

from ortak import baslat, yaz

ZAYIF = re.compile(r"123|qwerty|asdf|passw|parola|sifre|şifre|admin|(.)\1\1|(19|20)\d\d", re.I)


def sure(s):
    if s < 1:
        return "anında"
    for sinir, bolen, ad in ((60, 1, "saniye"), (3600, 60, "dakika"), (86400, 3600, "saat"),
                             (31536000, 86400, "gün"), (3153600000, 31536000, "yıl")):
        if s < sinir:
            return f"{int(s // bolen)} {ad}"
    return "yüzyıldan uzun"


def uret(uzunluk=20):
    alfabe = string.ascii_letters + string.digits + "!@#$%^&*-_=+?"
    return "".join(secrets.choice(alfabe) for _ in range(uzunluk))


def sizinti_sayisi(p):
    """HIBP k-anonimlik: SHA-1 özetinin yalnızca ilk 5 karakteri gönderilir."""
    h = hashlib.sha1(p.encode()).hexdigest().upper()
    istek = urllib.request.Request("https://api.pwnedpasswords.com/range/" + h[:5],
                                   headers={"User-Agent": "801shanks"})
    with urllib.request.urlopen(istek, timeout=8) as cevap:
        for satir in cevap.read().decode().splitlines():
            son, _, adet = satir.partition(":")
            if son == h[5:]:
                return int(adet)
    return 0


def calistir(args):
    p = getpass.getpass("Parola (boş = yeni üret) > ")
    if not p:
        return yaz("ok", "Yeni parola:", uret(int(args[0]) if args else 20), kaydet=False)
    gruplar = ((str.islower, 26), (str.isupper, 26), (str.isdigit, 10),
               (lambda c: not c.isalnum(), 33))
    havuz = sum(n for test, n in gruplar if any(map(test, p)))
    zayif = bool(ZAYIF.search(p))
    bit = len(p) * math.log2(havuz or 1) * (0.5 if zayif else 1)
    seviye, ad = (("kotu", "Zayıf") if bit < 50 else
                  ("uyari", "Orta") if bit < 75 else ("ok", "Güçlü"))
    yaz(seviye, ad, f"(yaklaşık {bit:.0f} bit entropi)")
    yaz(seviye, "Tahmini kırılma süresi:", sure(2 ** min(bit, 200) / 2e10))
    if zayif:
        yaz("kotu", "Tahmin edilebilir kalıp var")
    yaz("bilgi", "Varsayım:", "saniyede 10 milyar deneme (kaba tahmin)")
    try:
        n = sizinti_sayisi(p)
        yaz("kotu" if n else "ok", "Sızıntı veritabanı:",
            f"{n} kez görülmüş, hemen değiştir" if n else "bulunmadı")
    except OSError:
        yaz("uyari", "Sızıntı kontrolü yapılamadı (internet?)")


if __name__ == "__main__":
    baslat(calistir)

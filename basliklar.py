"""Bir sitenin HTTP güvenlik başlıklarını ve çerez bayraklarını denetler."""
import urllib.error
import urllib.request

from ortak import baslat, sor, yaz

BASLIKLAR = {"Strict-Transport-Security": "HTTPS zorlaması",
             "Content-Security-Policy": "XSS etkisini azaltma",
             "X-Frame-Options": "clickjacking koruması",
             "X-Content-Type-Options": "MIME koklama koruması",
             "Referrer-Policy": "adres sızıntısı koruması",
             "Permissions-Policy": "tarayıcı izin kısıtı"}


def calistir(args):
    url = args[0] if args else sor("Site adresi")
    url = url if url.startswith(("http://", "https://")) else "https://" + url
    istek = urllib.request.Request(url, headers={"User-Agent": "801shanks"})
    try:
        cevap = urllib.request.urlopen(istek, timeout=10)
    except urllib.error.HTTPError as hata:
        cevap = hata
    var = 0
    for ad, aciklama in BASLIKLAR.items():
        mevcut = cevap.headers.get(ad) is not None
        var += mevcut
        yaz("ok" if mevcut else "uyari", ad, f"({aciklama}){'' if mevcut else ' EKSİK'}")
    for cerez in cevap.headers.get_all("Set-Cookie") or []:
        eksik = [b for b in ("Secure", "HttpOnly", "SameSite") if b.lower() not in cerez.lower()]
        if eksik:
            yaz("uyari", "Çerez " + cerez.split("=")[0] + ":", "eksik " + ", ".join(eksik))
    yaz("bilgi", "Not:", f"{var}/{len(BASLIKLAR)} başlık mevcut")


if __name__ == "__main__":
    baslat(calistir)

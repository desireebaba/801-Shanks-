"""Şüpheli URL'leri puanlar. Siteye bağlanmaz. Kullanım: python oltalama.py URL [URL ...]"""
import re
from urllib.parse import urlsplit

from ortak import baslat, sor, yaz

MARKALAR = {  # marka: gerçek alan adları
    "paypal": ("paypal",), "apple": ("apple",), "google": ("google",),
    "instagram": ("instagram",), "whatsapp": ("whatsapp",), "netflix": ("netflix",),
    "ziraat": ("ziraat", "ziraatbank"), "garanti": ("garanti", "garantibbva"),
    "akbank": ("akbank",), "trendyol": ("trendyol",), "hepsiburada": ("hepsiburada",),
    "edevlet": (),
}


def incele(url):
    u = urlsplit(url if "://" in url else "https://" + url)
    h = (u.hostname or "").rstrip(".")
    if not h:
        return yaz("kotu", "Geçersiz adres:", url)
    parca = h.split(".")
    sira = 3 if re.search(r"\.(com|gov|org|net|co|edu)\.\w\w$", h) else 2
    alan = parca[-sira] if len(parca) >= sira else h
    marka = next((m for m, gercek in MARKALAR.items() if m in h and alan not in gercek), None)
    kurallar = [
        (u.scheme != "https", 15, "HTTPS kullanmıyor"),
        (h.replace(".", "").isdigit() or ":" in h, 35, "Alan adı yerine IP adresi"),
        ("xn--" in h or not h.isascii(), 35, "Benzer harf (punycode) hilesi olabilir"),
        ("@" in u.netloc, 35, "'@' ile gerçek adres gizlenmiş"),
        (marka, 35, f"Marka taklidi şüphesi: {marka}"),
        (len(parca) > 4, 15, "Çok fazla alt alan adı"),
        (re.search(r"\.(zip|mov|xyz|top|tk|ml|cf|gq|click|icu)$", h), 20, "Riskli uzantı"),
        (h in ("bit.ly", "tinyurl.com", "t.co", "is.gd", "cutt.ly"), 25, "Kısaltılmış bağlantı"),
        (re.search(r"login|giris|verify|dogrula|secure|hesap|odul|hediye|kargo", url, re.I),
         15, "Yem kelime içeriyor"),
    ]
    bulgular = [(puan, ad) for kosul, puan, ad in kurallar if kosul]
    skor = min(100, sum(puan for puan, _ in bulgular))
    seviye = "kotu" if skor >= 50 else "uyari" if skor >= 20 else "ok"
    yaz(seviye, f"Risk puanı {skor}/100, gerçek sunucu:", h)
    for puan, ad in bulgular:
        yaz("uyari", ad, f"(+{puan})")
    yaz("bilgi", "Not:", "düşük puan güvenli olduğunu kanıtlamaz")


def calistir(args):
    for url in args or [sor("Şüpheli URL")]:
        incele(url)


if __name__ == "__main__":
    baslat(calistir)

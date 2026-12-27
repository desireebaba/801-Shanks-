"""SSH ve web loglarında saldırı izi arar. Kullanım: python log_avcisi.py auth.log[.gz]"""
import gzip
import io
import os
import re
from collections import Counter

from ortak import baslat, sor, yaz

KALIPLAR = {
    "SQL enjeksiyonu izi": r"union(\s|\+|%20)+select|or(\s|\+|%20)+1=1",
    "Dizin gezinme izi": r"\.\./|%2e%2e",
    "XSS izi": r"<script|%3cscript",
    "Komut enjeksiyonu izi": r"(;|%3b|\|)(\s|\+|%20)*(wget|curl|cat)(\s|\+|%20)",
    "Hassas dosya taraması": r"/\.env|/\.git/|wp-login|phpmyadmin",
}
ORNEK = ("sshd: Failed password for root from 203.0.113.45 port 22\n" * 6
         + "sshd: Accepted password for root from 203.0.113.45 port 22\n"
         + '198.51.100.7 "GET /p?id=1+UNION+SELECT+1"\n198.51.100.9 "GET /../../etc/passwd"\n')


def calistir(args):
    yol = os.path.expanduser(args[0] if args else sor("Log dosyası (boş = örnek veri)"))
    ac = gzip.open if yol.endswith(".gz") else open
    hatalar, izler, ihlal = Counter(), Counter(), set()
    with (ac(yol, "rt", encoding="utf-8", errors="replace") if yol else io.StringIO(ORNEK)) as f:
        for satir in f:
            if m := re.search(r"Failed password.* from (\S+)", satir):
                hatalar[m[1]] += 1
            if (m := re.search(r"Accepted \w+.* from (\S+)", satir)) and hatalar[m[1]] >= 5:
                ihlal.add(m[1])
            for ad, kalip in KALIPLAR.items():
                if re.search(kalip, satir, re.I):
                    ip = re.search(r"\d{1,3}(\.\d{1,3}){3}", satir)
                    izler[ad, ip[0] if ip else "?"] += 1
    for ip in ihlal:
        yaz("kotu", "OLASI İHLAL:", f"{ip} art arda hatadan sonra giriş yaptı")
    for ip, n in hatalar.most_common(20):
        yaz("kotu" if n >= 5 else "uyari", ip,
            f"{n} başarısız giriş" + (" (kaba kuvvet)" if n >= 5 else ""))
    for (ad, ip), n in izler.most_common(20):
        yaz("uyari", ad, f"{ip}, {n} satır")
    if not (hatalar or izler):
        yaz("ok", "Bilinen bir iz bulunamadı")


if __name__ == "__main__":
    baslat(calistir)

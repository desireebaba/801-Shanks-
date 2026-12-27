"""JWT içeriğini çözer, zayıf noktaları raporlar. İmza doğrulamaz."""
import base64
import json
import time

from ortak import baslat, sor, yaz


def coz(parca):
    veri = json.loads(base64.urlsafe_b64decode(parca + "=" * (-len(parca) % 4)))
    if not isinstance(veri, dict):
        raise ValueError("JWT bölümü nesne değil")
    return veri


def calistir(args):
    token = args[0] if args else sor("JWT")
    try:
        baslik, govde = map(coz, token.split(".")[:2])
    except ValueError:
        return yaz("kotu", "Çözülemedi:", "geçerli bir JWT değil")
    alg = str(baslik.get("alg", "?"))
    if alg.lower() == "none":
        yaz("kotu", "KRİTİK:", "alg=none, token imzasız")
    else:
        yaz("bilgi", "Algoritma:", alg)
    exp = govde.get("exp")
    if not isinstance(exp, (int, float)):
        yaz("uyari", "exp alanı yok:", "token süresiz olabilir")
    elif exp < time.time():
        yaz("uyari", "Süresi dolmuş:", time.ctime(exp))
    else:
        yaz("ok", "Geçerlilik sonu:", time.ctime(exp))
    hassas = [k for k in govde if any(s in k.lower() for s in ("pass", "secret", "sifre", "card"))]
    if hassas:
        yaz("kotu", "Payload'da hassas alan:", ", ".join(hassas))
    yaz("bilgi", "Header:", json.dumps(baslik, ensure_ascii=False))
    yaz("bilgi", "Payload:", json.dumps(govde, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    baslat(calistir)

"""AES-256-GCM metin ve dosya kasası. Gerekli: cryptography paketi.

python kasa.py [sifrele|coz|dosya-sifrele|dosya-coz] [metin veya dosya]
"""
import base64
import getpass
import hashlib
import os
from pathlib import Path

from ortak import baslat, sor, yaz

ISLEMLER = {"1": "sifrele", "2": "coz", "3": "dosya-sifrele", "4": "dosya-coz"}


def calistir(args):
    try:
        from cryptography.exceptions import InvalidTag
        from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    except ImportError:
        return yaz("kotu", "Eksik paket:", "cryptography")
    islem = args[0] if args else ISLEMLER.get(
        sor("[1] Metin şifrele [2] Metin çöz [3] Dosya şifrele [4] Dosya çöz"))
    if islem not in ISLEMLER.values():
        return yaz("uyari", "Geçersiz seçim")
    dosya, sifrele = islem.startswith("dosya"), islem.endswith("sifrele")
    girdi = args[1] if len(args) > 1 else sor("Dosya yolu" if dosya else "Metin")
    if dosya:
        yol = Path(girdi).expanduser()
        veri = yol.read_bytes()
    else:
        veri = girdi.encode() if sifrele else base64.b64decode(girdi, validate=True)
    parola = getpass.getpass("Anahtar parola > ")
    if not parola:
        return yaz("uyari", "Parola boş olamaz")

    def anahtar(tuz):
        return AESGCM(hashlib.pbkdf2_hmac("sha256", parola.encode(), tuz, 600_000, 32))

    if sifrele:
        tuz, iv = os.urandom(16), os.urandom(12)
        sonuc = tuz + iv + anahtar(tuz).encrypt(iv, veri, None)
    else:
        try:
            sonuc = anahtar(veri[:16]).decrypt(veri[16:28], veri[28:], None)
        except (InvalidTag, ValueError):
            return yaz("kotu", "Çözülemedi:", "parola yanlış veya veri bozuk")
    if not dosya:
        if sifrele:
            return yaz("ok", "Şifreli metin:", base64.b64encode(sonuc).decode())
        return yaz("ok", "Çözülen metin:", sonuc.decode(), kaydet=False)
    ad = yol.name + ".enc" if sifrele else "cozulen-" + (
        yol.stem if yol.suffix == ".enc" else yol.name)
    with open(yol.with_name(ad), "xb") as f:  # var olan dosyanın üzerine yazmaz
        f.write(sonuc)
    yaz("ok", "Yazıldı:", yol.with_name(ad))


if __name__ == "__main__":
    baslat(calistir)

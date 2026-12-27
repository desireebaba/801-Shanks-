#!/usr/bin/env python3
"""801 Shanks: terminal için siber savunma araç arşivi.

python 801shanks.py                 menü (NO_ANIM=1 ile animasyonsuz)
python 801shanks.py log auth.log    aracı doğrudan çalıştır
"""
import sys
import time

import basliklar
import butunluk
import efekt
import eposta
import foto_temizle
import ioc
import jwt_rontgen
import kasa
import log_avcisi
import oltalama
import parola
import port_denetim
import sertifika
import sizinti
import subnet
from ortak import RAPOR, guvenli, rapor_kaydet, sor, yaz

GRUPLAR = [
    ("KİMLİK VE ŞİFRE", [
        ("parola", "Parola analizi ve üretimi", parola),
        ("kasa", "Şifre kasası (AES-256)", kasa),
        ("jwt", "JWT röntgeni", jwt_rontgen)]),
    ("TEHDİT AVI", [
        ("url", "Oltalama radarı", oltalama),
        ("eposta", "Sahte e-posta analizi", eposta),
        ("log", "Log avcısı", log_avcisi),
        ("ioc", "IOC ayıklayıcı", ioc),
        ("sizinti", "Sızıntı tarayıcı", sizinti)]),
    ("AĞ VE WEB", [
        ("port", "Yerel port denetimi", port_denetim),
        ("ssl", "SSL sertifika denetimi", sertifika),
        ("baslik", "Web güvenlik başlıkları", basliklar),
        ("subnet", "Subnet hesabı", subnet)]),
    ("DOSYA VE GİZLİLİK", [
        ("hash", "Dosya bütünlüğü", butunluk),
        ("foto", "Fotoğraf konum temizleyici", foto_temizle)]),
]
ARACLAR = [arac for _, liste in GRUPLAR for arac in liste]


def main():
    if len(sys.argv) > 1:
        modul = {kisa: m for kisa, _, m in ARACLAR}.get(sys.argv[1])
        if not modul:
            sys.exit("Araçlar: " + ", ".join(kisa for kisa, _, _ in ARACLAR))
        sys.exit(0 if guvenli(modul.calistir, sys.argv[2:]) else 1)

    numarali, gorunum, no = {}, [], 0
    for grup, liste in GRUPLAR:
        ogeler = []
        for _, ad, modul in liste:
            no += 1
            numarali[str(no)] = (ad, modul)
            ogeler.append((no, ad))
        gorunum.append((grup, ogeler))

    try:
        efekt.acilis(len(ARACLAR))
        ilk = True
        while True:
            efekt.temizle()
            efekt.banner(ilk)
            efekt.menu(gorunum, ilk)
            ilk = False
            secim = efekt.komut()
            if secim in ("0", "q"):
                break
            if secim not in numarali:
                yaz("uyari", "Geçersiz seçim")
                time.sleep(1)
                continue
            ad, modul = numarali[secim]
            efekt.modul_ac(ad)
            RAPOR.clear()
            guvenli(modul.calistir, [])
            if sor("\nEnter: menü, r: raporu kaydet").lower() == "r":
                guvenli(rapor_kaydet, None)
                sor("Menü için Enter")
        efekt.kapanis()
    except (KeyboardInterrupt, EOFError):
        print("\033[0m\033[?25h")


if __name__ == "__main__":
    main()

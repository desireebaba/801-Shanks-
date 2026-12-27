"""801 Shanks terminal efektleri: animasyonlar, banner ve menü."""
import os
import random
import shutil
import sys
import time

from ortak import ANIM, boya

BANNER = r"""
           ___   __   _
          ( _ ) /  \ / |
          / _ \| () || |
          \___/ \__/ |_|
 ___  _  _    _    _  _  _  __ ___
/ __|| || |  /_\  | \| || |/ // __|
\__ \| __ | / _ \ | .` || ' < \__ \
|___/|_||_|/_/ \_\|_|\_||_|\_\|___/
"""
ATES = (196, 196, 160, 160, 202, 208, 214, 220)  # kırmızıdan altına geçiş
G = 36  # menü kutusunun iç genişliği


def temizle():
    if sys.stdout.isatty():
        os.system("cls" if os.name == "nt" else "clear")


def bekle(saniye):
    if ANIM:
        time.sleep(saniye)


def daktilo(metin, kod="97", hiz=0.012):
    for harf in metin:
        sys.stdout.write(boya(harf, kod))
        sys.stdout.flush()
        bekle(hiz)
    print()


def cubuk(etiket, sure=0.6, en=16):
    if not ANIM:
        return
    for i in range(en + 1):
        dolu = "█" * i + "░" * (en - i)
        sys.stdout.write(f"\r {etiket[:14]:<14} {boya(dolu, '91')} {i * 100 // en:3}%")
        sys.stdout.flush()
        time.sleep(sure / en)
    print()


def matrix(sure=1.6):
    en, boy = shutil.get_terminal_size()
    boy = max(8, min(boy - 1, 28))
    damla = [random.randint(-boy, 0) for _ in range(en)]
    bitis = time.time() + sure
    try:
        sys.stdout.write("\033[?25l")  # imleci gizle
        while time.time() < bitis:
            kare = []
            for x in range(0, en, 2):
                y = damla[x]
                for konum, renk in ((y, "97"), (y - 1, "91"), (y - 4, "31")):
                    if 0 < konum <= boy:
                        harf = random.choice("801SHANKS#$%&*+=<>")
                        kare.append(f"\033[{konum};{x + 1}H\033[{renk}m{harf}")
                if 0 < y - 8 <= boy:
                    kare.append(f"\033[{y - 8};{x + 1}H ")
                damla[x] = y + 1 if y - 8 < boy else random.randint(-10, 0)
            sys.stdout.write("".join(kare))
            sys.stdout.flush()
            time.sleep(0.05)
    finally:
        sys.stdout.write("\033[0m\033[?25h")


def banner(animasyonlu=False):
    for i, satir in enumerate(BANNER.strip("\n").splitlines()):
        print(boya(satir, f"38;5;{ATES[i % len(ATES)]};1"))
        if animasyonlu:
            bekle(0.07)


def acilis(modul_sayisi):
    temizle()
    if not ANIM:
        return
    matrix()
    temizle()
    for satir in ("Çekirdek başlatıldı", f"{modul_sayisi} modül yüklendi", "Kalkan aktif"):
        daktilo(f"[  OK  ] {satir}", "92", 0.015)
    cubuk("Sistem", 0.8)
    time.sleep(0.3)
    temizle()


def menu(gruplar, animasyonlu=False):
    kenar = boya("║", "91")

    def cizgi(sol, orta, sag):
        print(boya(sol + orta * G + sag, "91"))

    def satir(icerik):
        print(kenar + icerik + kenar)
        if animasyonlu:
            bekle(0.025)

    cizgi("╔", "═", "╗")
    satir(boya(f" {time.strftime('%H:%M')}  •  sistem hazır".ljust(G), "90"))
    for grup, ogeler in gruplar:
        cizgi("╟", "─", "╢")
        satir(boya(f" ▸ {grup}".ljust(G), "93;1"))
        for no, ad in ogeler:
            satir(f"  {boya(f'[{no:>2}]', '91;1')} {ad:<29}")
    cizgi("╟", "─", "╢")
    satir(f"  {boya('[ 0]', '91;1')} {'Çıkış':<29}")
    cizgi("╚", "═", "╝")


def komut():
    print(boya("┌──(", "91") + boya("801@shanks", "97;1") + boya(")-[menü]", "91"))
    return input(boya("└─▶ ", "91;1")).strip()


def modul_ac(ad):
    temizle()
    cubuk("Modül açılıyor", 0.35)
    temizle()
    buyuk = ad.replace("i", "İ").replace("ı", "I").upper()
    daktilo(f"▓▒░ {buyuk} ░▒▓", "91;1", 0.015)
    print(boya("─" * (G + 2), "90"))


def kapanis():
    print()
    daktilo("Oturum kapatılıyor...", "91", 0.02)
    cubuk("Kapatılıyor", 0.5)
    temizle()
    daktilo("801 Shanks • güvende kal.", "91;1", 0.035)

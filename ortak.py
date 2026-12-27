"""801 Shanks ortak yardımcıları: renkli çıktı, giriş ve hata yakalama."""
import os
import sys
import time

for akis in (sys.stdout, sys.stderr):
    getattr(akis, "reconfigure", lambda **_: None)(errors="replace")
RENK = sys.stdout.isatty() and "NO_COLOR" not in os.environ
if os.name == "nt":
    os.system("")  # Windows terminalinde ANSI renklerini açar


ANIM = RENK and "NO_ANIM" not in os.environ
RAPOR = []


def rapor_kaydet(_=None):
    ad = time.strftime("rapor-%Y%m%d-%H%M%S.txt")
    with open(ad, "w", encoding="utf-8") as f:
        f.write("801 Shanks raporu\n" + "\n".join(RAPOR) + "\n")
    print("Rapor kaydedildi:", os.path.abspath(ad))


def boya(metin, kod):
    return f"\033[{kod}m{metin}\033[0m" if RENK else str(metin)


def temiz(metin):
    """Kaçış dizilerini etkisizleştirir: log ve dosya içeriği güvenilmezdir."""
    return "".join(c if c in "\n\t" or not (ord(c) < 32 or 127 <= ord(c) < 160) else "?"
                   for c in str(metin))


def yaz(seviye, baslik, deger="", kaydet=True):
    simge, kod = {"ok": ("[+]", "92"), "uyari": ("[!]", "93"),
                  "kotu": ("[x]", "91"), "bilgi": ("[i]", "96")}[seviye]
    print(boya(simge, kod), boya(temiz(baslik), "1"), temiz(deger))
    if kaydet:  # parola gibi gizli çıktılar rapora girmez
        RAPOR.append(f"{simge} {temiz(baslik)} {temiz(deger)}")
    if ANIM and len(RAPOR) <= 30:  # ilk satırlar akarak gelsin
        time.sleep(0.05)


def sor(soru):
    return input(boya(f"[?] {soru} ▶ ", "93")).strip()


def guvenli(calistir, args):
    """Aracı çalıştırır; hatayı okunur biçimde gösterir."""
    try:
        calistir(args)
        return True
    except (KeyboardInterrupt, EOFError):
        print()
    except (OSError, ValueError, OverflowError) as hata:
        yaz("kotu", "Hata:", hata)
    return False


def baslat(calistir):
    sys.exit(0 if guvenli(calistir, sys.argv[1:]) else 1)

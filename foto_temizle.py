"""JPEG fotoğraftaki konum ve cihaz bilgilerini (EXIF) temizler. Aslı değişmez."""
from pathlib import Path

from ortak import baslat, sor, yaz


def calistir(args):
    yol = Path(args[0] if args else sor("JPEG dosyası")).expanduser()
    veri = yol.read_bytes()
    if veri[:2] != b"\xff\xd8":
        return yaz("uyari", "Yalnızca JPEG desteklenir")
    temiz, i, silinen, gps = bytearray(veri[:2]), 2, 0, False
    while i + 4 <= len(veri) and veri[i] == 0xFF and veri[i + 1] != 0xDA:
        n = int.from_bytes(veri[i + 2:i + 4], "big") + 2
        parca = veri[i:i + n]
        if veri[i + 1] in (0xE1, 0xED, 0xFE):  # EXIF/XMP, IPTC, yorum
            silinen += 1
            gps = gps or any(iz in parca for iz in (b"GPS", b"\x88\x25", b"\x25\x88"))
        else:
            temiz += parca
        i += n
    if not silinen:
        return yaz("ok", "Silinecek üstveri bulunamadı")
    hedef = yol.with_name("temiz-" + yol.name)
    with open(hedef, "xb") as f:
        f.write(temiz + veri[i:])
    if gps:
        yaz("kotu", "Fotoğrafta olası konum bilgisi vardı")
    yaz("ok", f"{silinen} üstveri bölümü silindi:", hedef)
    yaz("bilgi", "Not:", "yön bilgisi de silindiği için fotoğraf dönük görünebilir")


if __name__ == "__main__":
    baslat(calistir)

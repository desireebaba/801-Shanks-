# 801 Shanks (terminal sürümü)

Savunma amaçlı 8 araç. Python 3.8+ yeterli.

    python 801shanks.py                  # menü
    python 801shanks.py log auth.log     # doğrudan araç

| Komut | Örnek |
|---|---|
| parola | `python 801shanks.py parola` |
| hash | `python 801shanks.py hash dosya.iso <beklenen_hash>` veya bir klasör |
| kasa | `python 801shanks.py kasa sifrele` |
| url | `python 801shanks.py url http://ornek.xyz/giris` |
| jwt | `python 801shanks.py jwt <token>` |
| log | `python 801shanks.py log auth.log` |
| sizinti | `python 801shanks.py sizinti ./proje` |
| subnet | `python 801shanks.py subnet 10.0.0.0/22` |

Yeni araçlar: `port`, `ssl`, `baslik`, `foto`, `eposta`, `ioc`.
Menüde bir araçtan sonra `r` yazınca rapor kaydedilir.

Sadece kasa ek paket ister: `pip install cryptography`
(Termux: `pkg install python-cryptography`).

Klasör bütünlüğünde ilk çalıştırma referans kaydeder; yeni referans için
`.801shanks.json` dosyasını silin. Yalnızca kendinize ait veya yetkili olduğunuz
veriler üzerinde kullanın.

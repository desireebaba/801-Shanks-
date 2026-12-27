"""Bir sitenin TLS sertifikasını ve sürümünü denetler."""
import socket
import ssl
import time

from ortak import baslat, sor, yaz


def calistir(args):
    alan = (args[0] if args else sor("Alan adı")).split("//")[-1].split("/")[0]
    try:
        with socket.create_connection((alan, 443), timeout=8) as s:
            with ssl.create_default_context().wrap_socket(s, server_hostname=alan) as t:
                sertifika, surum, sifre = t.getpeercert(), t.version(), t.cipher()[0]
    except ssl.SSLCertVerificationError as hata:
        return yaz("kotu", "Sertifika GEÇERSİZ:", hata.verify_message)
    kalan = int((ssl.cert_time_to_seconds(sertifika["notAfter"]) - time.time()) // 86400)
    veren = dict(x[0] for x in sertifika["issuer"]).get("organizationName", "?")
    yaz("ok", "Sertifika geçerli, veren:", veren)
    yaz("uyari" if kalan < 21 else "ok", "Kalan süre:", f"{kalan} gün ({sertifika['notAfter']})")
    yaz("ok" if surum == "TLSv1.3" else "uyari", "Protokol:", f"{surum}, {sifre}")


if __name__ == "__main__":
    baslat(calistir)

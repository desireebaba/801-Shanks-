"""Kendi yerel ağındaki cihazın açık portlarını denetler."""
import ipaddress
import socket
from concurrent.futures import ThreadPoolExecutor

from ortak import baslat, sor, yaz

SERVIS = {21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP", 53: "DNS", 80: "HTTP", 110: "POP3",
          139: "NetBIOS", 143: "IMAP", 443: "HTTPS", 445: "SMB", 1433: "MSSQL", 3306: "MySQL",
          3389: "RDP", 5432: "PostgreSQL", 5555: "ADB", 5900: "VNC", 6379: "Redis",
          8080: "HTTP-alt", 27017: "MongoDB"}
RISKLI = {21, 23, 139, 445, 3389, 5555, 5900, 6379, 27017}


def calistir(args):
    hedef = args[0] if args else sor("Yerel IP (boş = bu cihaz)") or "127.0.0.1"
    ip = socket.gethostbyname(hedef)
    if not ipaddress.ip_address(ip).is_private:
        return yaz("kotu", "Reddedildi:", "yalnızca kendi yerel ağın denetlenebilir")

    def acik(port):
        with socket.socket() as s:
            s.settimeout(0.6)
            return s.connect_ex((ip, port)) == 0

    with ThreadPoolExecutor(20) as havuz:
        bulunan = [p for p, a in zip(SERVIS, havuz.map(acik, SERVIS)) if a]
    for p in bulunan:
        yaz("kotu" if p in RISKLI else "bilgi", f"{p}/tcp açık:",
            SERVIS[p] + (" (gerekmiyorsa kapat)" if p in RISKLI else ""))
    yaz("ok", f"{len(SERVIS)} port denetlendi, {len(bulunan)} açık")


if __name__ == "__main__":
    baslat(calistir)

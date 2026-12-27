"""CIDR hesaplayıcı (IPv4 ve IPv6). Kullanım: python subnet.py 192.168.1.0/24"""
import ipaddress

from ortak import baslat, sor, yaz


def calistir(args):
    ag = ipaddress.ip_network(args[0] if args else sor("CIDR (örn. 10.0.0.0/22)"), strict=False)
    kenar = ag.version == 4 and ag.prefixlen < 31  # ağ ve yayın adresi host sayılmaz
    ilk, son = (ag[1], ag[-2]) if kenar else (ag[0], ag[-1])
    yaz("ok", "Ağ adresi:", ag.with_prefixlen)
    yaz("bilgi", "Alt ağ maskesi:", ag.netmask)
    yaz("bilgi", "Son adres:", ag.broadcast_address)
    yaz("bilgi", "Host aralığı:", f"{ilk} - {son}")
    yaz("bilgi", "Kullanılabilir adres:", ag.num_addresses - 2 if kenar else ag.num_addresses)
    yaz("bilgi", "Tür:", "Loopback" if ag.is_loopback else "Özel ağ" if ag.is_private else "Genel")


if __name__ == "__main__":
    baslat(calistir)

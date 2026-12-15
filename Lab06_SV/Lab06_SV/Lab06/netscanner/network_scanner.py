# Xoa dong nay, tu go ma theo hinh trong tai lieu Lab 6.
from scapy.all import ARP, Ether, srp, conf
import ipaddress

iface, my_ip, gateway = conf.route.route("0.0.0.0")

if not ipaddress.IPv4Address(gateway).is_private or gateway == "0.0.0.0":
    raise SystemExit("Gateway khong phu hop")

card = conf.ifaces.dev_from_networkname(iface)

print("Card mang:", card.name)
print("IP may:", my_ip)
print("Gateway:", gateway)

confirm = input("Dung mang rieng duoc phep? (y/n): ")

if confirm.lower() != "y":
    raise SystemExit("Da huy")

packet = Ether(dst="ff:ff:ff:ff:ff:ff") / ARP(pdst=gateway)

answered, unanswered = srp(
    packet,
    iface=iface,
    timeout=3,
    verbose=False
)

if not answered:
    print("No ARP reply")

for sent, received in answered:
    print("IP:", received.psrc)
    print("MAC:", received.hwsrc)
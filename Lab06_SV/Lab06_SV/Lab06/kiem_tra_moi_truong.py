# Xoa dong nay, tu go ma theo hinh trong tai lieu Lab 6.
import sys
import os
from pathlib import Path

print("Python:", sys.version.split()[0])
print("Dang dung:", sys.executable)

try:
    import psutil
    import requests
    import scapy
    import telegram
    from scapy.all import conf
except ModuleNotFoundError as error:
    print("[LOI] Thieu thu vien:", error.name)
    raise SystemExit(1)

print("[OK] Scapy:", scapy.__version__)
print("[OK] Requests:", requests.__version__)
print("[OK] Psutil:", psutil.__version__)
print("[OK] Telegram:", telegram.__version__)

root = Path(os.environ.get("SystemRoot", r"C:\Windows"))

if (root / "System32" / "Npcap").is_dir():
    print("[OK] Da cai Npcap")
else:
    print("[LOI] Chua cai Npcap")

loopback = None

for card in conf.ifaces.values():
    if ("loopback" in card.name.lower()
        or "npf_loopback" in card.network_name.lower()
        or card.name == "lo"):
        loopback = card
        break

if loopback is not None:
    print("[OK] Card Loopback:", loopback.name)
else:
    print("[LOI] Khong thay Loopback")

try:
    iface, my_ip, gateway = conf.route.route("0.0.0.0")
    print("[i] Card mang:", iface)
    print("[i] IP:", my_ip)
    print("[i] Gateway:", gateway)
except (ValueError, OSError, KeyError):
    print("[LOI] Chua xac dinh duoc mang")
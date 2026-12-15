# Xoa dong nay, tu go ma theo hinh trong tai lieu Lab 6.
import os
from scapy.all import sniff, IP, TCP, conf

PORT = int(os.getenv("LAB6_PORT", "8080"))


def find_loopback():
    for card in conf.ifaces.values():
        if ("loopback" in card.name.lower()
            or "npf_loopback" in card.network_name.lower()
            or card.name == "lo"):
            return card
    return None


def show_packet(packet):
    if IP in packet and TCP in packet:
        ip = packet[IP]
        tcp = packet[TCP]

        print(
            f"{ip.src}:{tcp.sport} -> "
            f"{ip.dst}:{tcp.dport} "
            f"Flags={tcp.flags} Len={len(packet)}"
        )


loopback = find_loopback()

if loopback is None:
    raise SystemExit("Khong tim thay Loopback")

print(f"Listening for local TCP {PORT} (30 seconds)...", flush=True)

sniff(
    iface=loopback,
    filter=f"tcp port {PORT} and host 127.0.0.1",
    prn=show_packet,
    count=20,
    timeout=30,
    store=False
)
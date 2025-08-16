import sys
from scapy.all import sniff, IP, ICMP, TCP, UDP

protocol_map = {
    1: "ICMP",
    6: "TCP",
    17: "UDP"
}

def packet_callback(packet):
    if IP in packet:
        src = packet[IP].src
        dst = packet[IP].dst
        proto_name = "Other"

        if TCP in packet:
            proto_name = "TCP"
        elif UDP in packet:
            proto_name = "UDP"
        elif ICMP in packet:
            proto_name = "ICMP"

        print(f"[Packet] {src} -> {dst} | Protocol: {proto_name} | Length: {len(packet)}")

def start_sniffing(filter_proto, iface="Wi-Fi"):
    # Apply filter for scapy
    if filter_proto in ["icmp", "tcp", "udp"]:
        sniff(iface=iface, filter=filter_proto, prn=packet_callback, store=False)
    else:
        print("Invalid filter, sniffing all protocols...")
        sniff(iface=iface, prn=packet_callback, store=False)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        protocol = sys.argv[1].lower()
    else:
        protocol = "tcp"  # default

    print(f"Sniffer started with filter: {protocol.upper()}. Press CTRL+C to stop.")
    try:
        start_sniffing(protocol)
    except KeyboardInterrupt:
        print("\nSniffer stopped.")

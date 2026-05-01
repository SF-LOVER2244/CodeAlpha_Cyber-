from scapy.all import sniff, wrpcap
from scapy.layers.inet import IP, TCP, UDP, ICMP
from datetime import datetime

packets_list = []

def analyze(packet):
    if IP in packet:
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst

        protocol = "OTHER"
        src_port = "-"
        dst_port = "-"

        if packet.haslayer(TCP):
            protocol = "TCP"
            src_port = packet[TCP].sport
            dst_port = packet[TCP].dport

        elif packet.haslayer(UDP):
            protocol = "UDP"
            src_port = packet[UDP].sport
            dst_port = packet[UDP].dport

        elif packet.haslayer(ICMP):
            protocol = "ICMP"

        payload = bytes(packet[IP].payload)

        print("\n============== PACKET CAPTURED ==============")
        print("Time           :", datetime.now())
        print("Source IP      :", src_ip)
        print("Destination IP :", dst_ip)
        print("Protocol       :", protocol)
        print("Source Port    :", src_port)
        print("Destination Port:", dst_port)

        if payload:
            print("Payload (first 100 bytes):", payload[:100])
        else:
            print("Payload        : No Payload")

        packets_list.append(packet)

print("Network Sniffer Running... Press CTRL+C to stop\n")

try:
    sniff(prn=analyze, store=False)
except KeyboardInterrupt:
    print("\nStopping capture...")

    if packets_list:
        wrpcap("captured_packets.pcap", packets_list)
        print(f"Saved {len(packets_list)} packets to captured_packets.pcap")
    else:
        print("No packets captured.")
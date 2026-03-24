from scapy.all import ARP, Ether, srp

target = input("Enter IP range (e.g., 192.168.1.1/24): ")

arp = ARP(pdst=target)
ether = Ether(dst="ff:ff:ff:ff:ff:ff")

packet = ether / arp

result = srp(packet, timeout=3, verbose=1)[0]

if not result:
    print("No devices found. Check network or IP range.")
else:
    print("IP Address\tMAC Address")
    print("-----------------------------------------")
    for sent, received in result:
        print(received.psrc, "\t", received.hwsrc)

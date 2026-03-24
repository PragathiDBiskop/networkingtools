import nmap

scanner = nmap.PortScanner()

target = input("Enter IP: ")

scanner.scan(target, arguments='-F')

for host in scanner.all_hosts():
    print("Host:", host)
    for proto in scanner[host].all_protocols():
        ports = scanner[host][proto].keys()
        for port in ports:
            print(f"Port {port} is open")

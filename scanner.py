import socket
import threading
import time
from datetime import datetime


lock = threading.Lock()


results = []


common_ports = {
    20: "FTP Data",
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    67: "DHCP",
    68: "DHCP",
    80: "HTTP",
    110: "POP3",
    111: "RPC",
    123: "NTP",
    135: "MS RPC",
    139: "NetBIOS",
    143: "IMAP",
    161: "SNMP",
    389: "LDAP",
    443: "HTTPS",
    445: "SMB",
    587: "SMTP Submission",
    993: "IMAPS",
    995: "POP3S",
    1433: "MS SQL",
    1521: "Oracle DB",
    3306: "MySQL",
    3389: "RDP",
    5432: "PostgreSQL",
    5900: "VNC",
    6379: "Redis",
    8080: "HTTP Proxy"
}


def scan_port(target_ip, port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(0.5)

    try:
        result = sock.connect_ex((target_ip, port))

        if result == 0:
            service = common_ports.get(port, "Unknown")

            output = f"[OPEN]   Port {port:<5} Service: {service}"

            with lock:
                print(output)
                results.append(output)

        sock.close()

    except:
        pass



def save_report(target, start_port, end_port, elapsed):
    filename = "results.txt"

    with open(filename, "w") as file:
        file.write("=" * 50 + "\n")
        file.write("NETWORK PORT SCANNER REPORT\n")
        file.write("=" * 50 + "\n\n")

        file.write(f"Target      : {target}\n")
        file.write(f"Port Range  : {start_port}-{end_port}\n")
        file.write(f"Date & Time : {datetime.now()}\n")
        file.write(f"Scan Time   : {elapsed:.2f} seconds\n\n")

        if results:
            file.write("Open Ports\n")
            file.write("-" * 30 + "\n")

            for item in results:
                file.write(item + "\n")
        else:
            file.write("No open ports found.\n")

        file.write("\nEnd of Report\n")



def main():
    print("=" * 50)
    print(" SIMPLE NETWORK PORT SCANNER ")
    print("=" * 50)

    target = input("\nEnter Target IP or Hostname: ")

    try:
        target_ip = socket.gethostbyname(target)
    except socket.gaierror:
        print("Invalid hostname or IP.")
        return

    print(f"\nResolved IP: {target_ip}")

    try:
        start_port = int(input("Start Port : "))
        end_port = int(input("End Port   : "))
    except ValueError:
        print("Please enter valid numbers.")
        return

    print("\nScanning...\n")

    start_time = time.time()

    threads = []

    for port in range(start_port, end_port + 1):
        thread = threading.Thread(target=scan_port, args=(target_ip, port))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    end_time = time.time()
    elapsed = end_time - start_time

    print("\n" + "=" * 50)
    print("SCAN COMPLETED")
    print("=" * 50)
    print(f"Target      : {target}")
    print(f"IP Address  : {target_ip}")
    print(f"Ports Scanned : {start_port}-{end_port}")
    print(f"Open Ports  : {len(results)}")
    print(f"Time Taken  : {elapsed:.2f} seconds")

    save_report(target, start_port, end_port, elapsed)

    print("\nResults saved in 'results.txt'")


if __name__ == "__main__":
    main()
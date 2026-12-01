import socket
from datetime import datetime

# Basic Network Security Scanner
# Initial scan is limited to your own computer.

target = "127.0.0.1"

ports = [21, 22, 23, 25, 53, 80, 110, 135, 139, 443, 445, 3306, 3389, 8080]

print("=" * 50)
print("       PYTHON NETWORK SECURITY SCANNER")
print("=" * 50)

print(f"Target: {target}")
print(f"Scan started: {datetime.now()}")
print("-" * 50)

open_ports = []

for port in ports:
    scanner = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    scanner.settimeout(0.5)

    result = scanner.connect_ex((target, port))

    if result == 0:
        print(f"[OPEN] Port {port}")
        open_ports.append(port)
    else:
        print(f"[CLOSED/FILTERED] Port {port}")

    scanner.close()

print("-" * 50)
print("SCAN SUMMARY")
print(f"Total ports checked: {len(ports)}")
print(f"Open ports found: {len(open_ports)}")
print(f"Scan completed: {datetime.now()}")

print("=" * 50)
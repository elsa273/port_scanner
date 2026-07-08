import socket
from datetime import datetime

print("=" * 50)
print("      Beginner Python Port Scanner")
print("=" * 50)

# Get target host
target = input("Enter Target IP or Website (example: scanme.nmap.org): ")

try:
    target_ip = socket.gethostbyname(target)
except socket.gaierror:
    print("Error: Invalid hostname.")
    exit()

# Port range
start_port = int(input("Enter Start Port: "))
end_port = int(input("Enter End Port: "))

print("\nScanning Target:", target)
print("IP Address:", target_ip)
print("Time Started:", datetime.now())
print("-" * 50)

try:
    for port in range(start_port, end_port + 1):

        scanner = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        scanner.settimeout(0.5)

        result = scanner.connect_ex((target_ip, port))

        if result == 0:
            print(f"Port {port}: OPEN")

        scanner.close()

except KeyboardInterrupt:
    print("\nScan Stopped by User")

except Exception as e:
    print("Error:", e)

print("-" * 50)
print("Scanning Completed")

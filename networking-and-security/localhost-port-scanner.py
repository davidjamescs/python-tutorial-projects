import socket

# Default to the local machine. Only scan systems you own or have explicit permission to test.
target = "127.0.0.1"

print("Scanning:", target)
print("Ports: 1-1024")
print("----------------------")

for port in range(1, 1025):

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    sock.settimeout(0.5)

    result = sock.connect_ex((target, port))

    if result == 0:
        print(f"[OPEN] Port {port}")

    sock.close()

print("----------------------")
print("Scan complete.")
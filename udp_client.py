import socket

target_host = "127.0.0.1"  # your own computer
target_port = 9997

# create a socket object (IPv4, UDP)
client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
client.settimeout(5)  # don't wait forever for a reply

try:
    # send some data (no connect needed)
    client.sendto(b"AAABBBCCC", (target_host, target_port))

    # receive some data
    data, addr = client.recvfrom(4096)
    print(f"Received from {addr}: {data.decode(errors='replace')}")
except socket.timeout:
    print("No reply received")
except ConnectionResetError:
    print("Nothing is listening on that port")
finally:
    client.close()
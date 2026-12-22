import socket 
import threading


IP = '0.0.0.0'
PORT = 9998

def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((IP, PORT))
    server.listen(5)
    print(f"[*] Listening on {IP}:{PORT}")
    while True:
        client_socket, addr = server.accept()
        print(f"[*] Accepted connection from {addr[0]}:{addr[1]}")
        client_handler = threading.Thread(target=handle_client, args=(client_socket,))
        client_handler.start()
        
def handle_client(client_socket):
    with client_socket:
        request = client_socket.recv(1024)
        print(f"[*] Received: {request.decode(errors='replace')}")
        client_socket.send(b"ACK")
        
if __name__ == "__main__":
    main()